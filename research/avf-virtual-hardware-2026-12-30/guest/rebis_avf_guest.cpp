// 93
// rebis_avf_guest.cpp -- REBIS AVF guest payload (custom payload
// road): virtual-device frame server for ODORATVS / GVSTVS /
// RSV-T3 / TACTVS over vsock, VIRTUAL standing entire.
//
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
// Classification: Enterprise - Educational - Research & Development
// Method of Science, Aim of Religion
// Date: XXX day of December, Dies Mercurii, Sol in Capricorn,
//       Anno V:xii e.n. (2026 e.v.)
//
// Jung credited — Psychological Types 1921 — Personality lettering
// system used with attestation, not theft. REBIS SINVSYSV builds
// upon Jung + SINVSYSV. Simulations suggest, never prove.
//
// HYPOTHESIS: the guest side of the AVF virtual hardware seats
//   can stand as one portable C++17 payload: deterministic
//   synthetic vectors byte-agreeing with persona_v/avf_virtual.py,
//   vsock ports 9320/9321/9322/9304 seated, every frame labelled
//   VIRTUAL / SYNTHETIC / sensed=false -- transduction is not
//   claimed because no hypervisor smells, tastes, touches, or
//   embodies. METHOD: --selftest prints the four seq-0 frames as
//   JSON lines (chamber proof, any host); --serve binds AF_VSOCK
//   where the guest kernel offers it (AVF pVM / AVD road) and
//   refuses with reasoning/proof/lift where it does not.
// OBSERVATION: compiled and selftested chamber-side in the MAGVS
//   strike; pVM execution NOT claimed on x86_64/no-KVM desk VM.
// DOCTRINE: SM-S166V excluded, Knox unspent, no flash, no root;
//   the payload is a library of frames, never a sensor claim.
//
// 93 93/93 -- Love is the law, love under will.

#include <cmath>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>

#if defined(__linux__)
#include <sys/socket.h>
#include <unistd.h>
#ifndef AF_VSOCK
#define AF_VSOCK 40
#endif
struct sockaddr_vm_local {
  unsigned short svm_family;
  unsigned short svm_reserved1;
  unsigned int svm_port;
  unsigned int svm_cid;
  unsigned char svm_zero[4];
};
#endif

namespace {

// MECHANISM: device table mirrors persona_v.avf_virtual
// VIRTUAL_DEVICES seat-for-seat; divergence is a build failure
// the MAGVS parity check catches, not a silent drift.
struct Device {
  const char* channel;
  int seat;
  int vsock_port;
  int width;
};
const Device kDevices[] = {
    {"ODORATVS", 20, 9320, 8},
    {"GVSTVS", 21, 9321, 6},
    {"RSV-T3", 22, 9322, 4},
    {"TACTVS", 4, 9304, 16},
};

// MECHANISM: the same sine lattice as _synthetic_vector() in
// avf_virtual.py -- seed, seq, index in; unit-ranged vector out.
// Determinism is the proof road; SYNTHETIC is the honesty.
std::vector<double> SyntheticVector(const Device& d, int seed,
                                    int seq) {
  std::vector<double> out;
  for (int i = 0; i < d.width; ++i) {
    double x = std::sin(seed * 0.913 + seq * 0.371 + i * 1.717);
    double y = std::cos(seed * 0.317 + seq * 0.113 + i * 0.731);
    double v = 0.5 + 0.5 * x * y;
    double value;
    if (std::strcmp(d.channel, "ODORATVS") == 0)
      value = 0.6 + 0.8 * v;          // Rs/R0 ratio
    else if (std::strcmp(d.channel, "GVSTVS") == 0)
      value = -120.0 + 240.0 * v;     // mV vs reference
    else if (std::strcmp(d.channel, "RSV-T3") == 0)
      value = v;                      // body axes [0,1]
    else
      value = 9.8 * v * v;            // pressure grid
    out.push_back(value);
  }
  return out;
}

std::string FrameJson(const Device& d, int seed, int seq) {
  std::vector<double> v = SyntheticVector(d, seed, seq);
  std::string s = "{\"channel\":\"";
  s += d.channel;
  s += "\",\"seat\":" + std::to_string(d.seat);
  s += ",\"vsock_port\":" + std::to_string(d.vsock_port);
  s += ",\"seq\":" + std::to_string(seq);
  s += ",\"source_kind\":\"SYNTHETIC\",\"standing\":\"VIRTUAL\"";
  s += ",\"sensed\":false,\"sensor_claimed\":false,\"vector\":[";
  char buf[64];
  for (size_t i = 0; i < v.size(); ++i) {
    std::snprintf(buf, sizeof(buf), "%s%.6f", i ? "," : "", v[i]);
    s += buf;
  }
  s += "]}";
  return s;
}

int Serve() {
#if defined(__linux__)
  // DOCTRINE: bind one vsock listener per device; where the
  // kernel offers no AF_VSOCK (desk VM, no guest), refuse with
  // reasoning/proof/lift instead of pretending a chamber exists.
  for (const Device& d : kDevices) {
    int fd = ::socket(AF_VSOCK, SOCK_STREAM, 0);
    if (fd < 0) {
      std::fprintf(stderr,
          "REFUSED: AF_VSOCK unavailable for %s port %d\n"
          "  proof: socket() failed on this host; AVF pVM needs "
          "ARM64 + pKVM guest\n"
          "  lift: run inside AVF pVM / AVD guest on a supported "
          "host or unlocked test unit; SM-S166V excluded\n",
          d.channel, d.vsock_port);
      return 1;
    }
    sockaddr_vm_local addr{};
    addr.svm_family = AF_VSOCK;
    addr.svm_port = static_cast<unsigned int>(d.vsock_port);
    addr.svm_cid = 0xFFFFFFFFu;  // VMADDR_CID_ANY
    if (::bind(fd, reinterpret_cast<sockaddr*>(&addr),
               sizeof(addr)) != 0) {
      std::fprintf(stderr, "REFUSED: bind %s:%d failed\n",
                   d.channel, d.vsock_port);
      ::close(fd);
      return 1;
    }
    ::listen(fd, 1);
    std::printf("listening %s vsock:%d VIRTUAL\n", d.channel,
                d.vsock_port);
    // Chamber payload: accept loop is seated by the operator's
    // service wrapper; this strike proves bind-or-refuse.
    ::close(fd);
  }
  return 0;
#else
  std::fprintf(stderr, "REFUSED: non-Linux host, no AF_VSOCK\n");
  return 1;
#endif
}

}  // namespace

int main(int argc, char** argv) {
  if (argc > 1 && std::strcmp(argv[1], "--serve") == 0)
    return Serve();
  // Default: --selftest, the chamber proof road.
  for (const Device& d : kDevices)
    std::printf("%s\n", FrameJson(d, 93, 0).c_str());
  return 0;
}
