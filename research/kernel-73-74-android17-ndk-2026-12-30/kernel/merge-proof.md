# Merge + olddefconfig court — proof

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

- Kernel tree (read-only, O= in /tmp): `/home/hatch/workspace/avd/kernel/linux-7.3-rc5`
- Scratch: `/tmp/house-kernel-merge-probe` (ephemeral; proof lives here)

## Toolchain census

- host: x86_64
- clang: /usr/local/bin/clang Ubuntu clang version 23.1.8 (++20261201074025+07d1eed783f3-1~exp1~20261201194036.104)
- ld.lld: /usr/local/bin/ld.lld
- gcc: /usr/bin/gcc
- aarch64-linux-gnu-gcc: ABSENT
- rustc: ABSENT
- bindgen: ABSENT
- ndk clang: /home/hatch/workspace/pqpe-ndk/ndk/android-ndk-r30/toolchains/llvm/prebuilt/linux-x86_64/bin/clang
- /dev/kvm: ABSENT

## house-7.3.fragment

- merge_config.sh exit: 0
- make O= olddefconfig exit: 2 (refusal recorded in merge-proof.json; tree not clean, never mrproper'd by this probe)
- conf --olddefconfig exit: 0
- Requested: 245 · Kept exact: 245 · Dropped/changed: 0

Merge warnings (first 40):

- Value of CONFIG_RFKILL is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_EXYNOS_ACPM_PROTOCOL is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_BLK_DEV_DM is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_MEDIA_SUPPORT is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_DRM is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_SOUND is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_SND is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_SND_SOC is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_USB_CONFIGFS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_DMABUF_HEAPS_SYSTEM is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_BTRFS_FS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_FUSE_FS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_OVERLAY_FS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_CRYPTO_CHACHA20 is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:
- Value of CONFIG_FTRACE is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.3.fragment:


## house-7.4.fragment

- merge_config.sh exit: 0
- make O= olddefconfig exit: 2 (refusal recorded in merge-proof.json; tree not clean, never mrproper'd by this probe)
- conf --olddefconfig exit: 0
- Requested: 246 · Kept exact: 242 · Dropped/changed: 4

Dropped or changed seats (each with the value it fell to):

- `CONFIG_ANDROID_BINDERFS` requested `y` → resolved `ABSENT`
- `CONFIG_ANDROID_BINDER_DEVICES` requested `"binder,hwbinder,vndbinder"` → resolved `ABSENT`
- `CONFIG_ANDROID_BINDER_IPC_RUST` requested `y` → resolved `ABSENT`
- `CONFIG_RUST` requested `y` → resolved `ABSENT`

Merge warnings (first 40):

- Value of CONFIG_RFKILL is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_EXYNOS_ACPM_PROTOCOL is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_BLK_DEV_DM is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_MEDIA_SUPPORT is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_DRM is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_SOUND is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_SND is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_SND_SOC is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_USB_CONFIGFS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_DMABUF_HEAPS_SYSTEM is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_BTRFS_FS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_FUSE_FS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_OVERLAY_FS is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_CRYPTO_CHACHA20 is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:
- Value of CONFIG_FTRACE is redefined by fragment /home/hatch/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/house-7.4.fragment:

93 — Live, Love, and let Love, Live.
