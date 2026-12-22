/* 93 — ntsync_init.c: PID 1 probe for the clean AVD kernel. XXI Dec 2026 e.v.
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek,
 * -ARR). All Rights Reserved without Prejudice. Under the Authority of the
 * Living Man, standing in his Reservation. EE-ARR-FR 1.2.
 * Scientific Illuminism: Method of Science, Aim of Religion.
 *
 * MECHANISM: static aarch64 init for a minimal initramfs. Mounts devtmpfs,
 * opens /dev/ntsync, creates a semaphore, a manual-reset signaled event and
 * a mutex through the real uapi ioctls (include/uapi/linux/ntsync.h in the
 * staged 7.3-rc5 tree; numbers copied from that header, not memory),
 * WAIT_ANYs on the signaled event, releases+reads the semaphore, prints one
 * verdict line, powers off. No shell, no libc-dynamic, no Android needed.
 * DOCTRINE: CONFIG_NTSYNC=y in a .config is a claim; an answered ioctl in a
 * booted guest is proof. This probe exists to turn the first into the second
 * on a host with no /dev/kvm (TCG emulation is slow, but it is honest).
 */
#include <errno.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/mount.h>
#include <sys/reboot.h>
#include <sys/syscall.h>
#include <unistd.h>
#include <linux/reboot.h>

/* uapi structs/ioctls, verbatim shapes from linux/ntsync.h (7.3-rc5). */
struct ntsync_sem_args   { uint32_t count, max; };
struct ntsync_mutex_args { uint32_t owner, count; };
struct ntsync_event_args { uint32_t manual, signaled; };
struct ntsync_wait_args  { uint64_t timeout, objs; uint32_t count, index,
                           flags, owner, alert, pad; };
#define NTSYNC_IOC_CREATE_SEM   _IOW ('N', 0x80, struct ntsync_sem_args)
#define NTSYNC_IOC_SEM_RELEASE  _IOWR('N', 0x81, uint32_t)
#define NTSYNC_IOC_WAIT_ANY     _IOWR('N', 0x82, struct ntsync_wait_args)
#define NTSYNC_IOC_CREATE_MUTEX _IOW ('N', 0x84, struct ntsync_mutex_args)
#define NTSYNC_IOC_CREATE_EVENT _IOW ('N', 0x87, struct ntsync_event_args)
#define NTSYNC_IOC_EVENT_READ   _IOR ('N', 0x8d, struct ntsync_event_args)
#define NTSYNC_IOC_SEM_READ     _IOR ('N', 0x8b, struct ntsync_sem_args)

static int fails;
#define CHECK(name, expr) do { long _r = (long)(expr); \
    printf("NTSYNC-PROBE %s -> %ld%s\n", name, _r, \
           _r < 0 ? strerror(errno) : ""); fflush(stdout); \
    if (_r < 0) fails++; } while (0)

int main(void)
{
    printf("NTSYNC-PROBE start pid=%d\n", getpid()); fflush(stdout);
    /* devtmpfs may already be auto-mounted (CONFIG_DEVTMPFS_MOUNT); either
     * way /dev/ntsync must appear because the misc device registers at boot
     * (ntsync_misc_init is an __initcall in System.map). */
    if (mount("devtmpfs", "/dev", "devtmpfs", 0, NULL) < 0)
        printf("NTSYNC-PROBE mount devtmpfs -> %s (continuing)\n",
               strerror(errno));

    int dev = open("/dev/ntsync", O_RDWR);
    CHECK("open /dev/ntsync", dev);
    if (dev < 0) goto verdict;

    struct ntsync_sem_args sem = { .count = 1, .max = 4 };
    int semfd = ioctl(dev, NTSYNC_IOC_CREATE_SEM, &sem);
    CHECK("CREATE_SEM count=1 max=4", semfd);

    struct ntsync_event_args ev = { .manual = 1, .signaled = 1 };
    int evfd = ioctl(dev, NTSYNC_IOC_CREATE_EVENT, &ev);
    CHECK("CREATE_EVENT manual=1 signaled=1", evfd);

    struct ntsync_mutex_args mx = { .owner = (uint32_t)getpid(), .count = 1 };
    int mxfd = ioctl(dev, NTSYNC_IOC_CREATE_MUTEX, &mx);
    CHECK("CREATE_MUTEX owner=pid count=1", mxfd);

    if (evfd >= 0) {
        /* WAIT_ANY: objs points at an int fd array; owner must be nonzero
         * (setup_wait rejects owner==0 with EINVAL); timeout is absolute
         * CLOCK_MONOTONIC ns, U64_MAX = infinite — event is pre-signaled,
         * so this must return immediately with index 0. */
        int fds[1] = { evfd };
        struct ntsync_wait_args w = { .timeout = UINT64_MAX,
            .objs = (uint64_t)(uintptr_t)fds, .count = 1, .index = 99,
            .flags = 0, .owner = (uint32_t)getpid(), .alert = 0, .pad = 0 };
        int r = ioctl(dev, NTSYNC_IOC_WAIT_ANY, &w);
        printf("NTSYNC-PROBE WAIT_ANY -> %d index=%u\n", r, w.index);
        fflush(stdout);
        if (r < 0 || w.index != 0) fails++;

        struct ntsync_event_args rd = { 0, 0 };
        CHECK("EVENT_READ", ioctl(evfd, NTSYNC_IOC_EVENT_READ, &rd));
        printf("NTSYNC-PROBE event manual=%u signaled=%u\n",
               rd.manual, rd.signaled); fflush(stdout);
        if (rd.manual != 1 || rd.signaled != 1) fails++;
    }
    if (semfd >= 0) {
        /* SEM_RELEASE arg is in/out: in = release count, out = prev count
         * (ntsync_sem_release copy_from_user then put_user(prev_count)).
         * First strike passed 0xdead as the count and earned EOVERFLOW —
         * measured, marked, fixed. */
        uint32_t prev = 1;
        CHECK("SEM_RELEASE count=1", ioctl(semfd, NTSYNC_IOC_SEM_RELEASE, &prev));
        printf("NTSYNC-PROBE sem prev_count=%u\n", prev); fflush(stdout);
        if (prev != 1) fails++;
        struct ntsync_sem_args rd = { 0, 0 };
        CHECK("SEM_READ", ioctl(semfd, NTSYNC_IOC_SEM_READ, &rd));
        printf("NTSYNC-PROBE sem count=%u max=%u\n", rd.count, rd.max);
        fflush(stdout);
        if (rd.count != 2 || rd.max != 4) fails++;
    }

verdict:
    printf("NTSYNC-PROBE VERDICT %s fails=%d\n",
           fails ? "FAIL" : "PASS", fails);
    fflush(stdout);
    sync();
    reboot(LINUX_REBOOT_CMD_POWER_OFF);
    for (;;) pause(); /* poweroff under QEMU exits; never fall through */
    return fails;
}
/* Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live. */
