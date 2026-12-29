// 93
// JNI SEAT STUB — thin bridge over the portable core (Slice C)
// XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
//
// MECHANISM: on Android (__ANDROID__ + jni.h from the NDK) this file
// exposes encode/decode/deviceGate to Java as
// com.bleats.tritonal.Tritonal64; off Android it compiles as a host
// stub whose main() proves the bridge logic chamber-side. The bridge
// carries values only — every policy decision stays in tritonal64.hpp.
// DOCTRINE: a stub is printed as a stub. No handset claim is made:
// SM-S166V excluded by construction, Knox unspent, no privileged API,
// and the only Android road ever seated is a dedicated SM-A166B/E/M
// test unit under the founder's hand. Chamber proof != handset proof.
// 93 — Live, Love, and let Love, Live.
#include "tritonal64.hpp"
#include <cstdio>

namespace {
// MECHANISM: pack/unpack the ten fields across the bridge as one
// int array in Word order; refusals return their named code, never
// an exception across the seat.
int bridge_encode(const int f[10], uint64_t& out) {
  tritonal::Word w{f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[7], f[8], f[9]};
  return static_cast<int>(tritonal::encode(w, out));
}
int bridge_decode(uint64_t word, int f[10]) {
  tritonal::Word w{};
  tritonal::Refusal r = tritonal::decode(word, w);
  if (r == tritonal::Refusal::kOk) {
    f[0]=w.anchor; f[1]=w.tonvs; f[2]=w.matrix; f[3]=w.seed13;
    f[4]=w.intensity8; f[5]=w.vx; f[6]=w.vy; f[7]=w.vz; f[8]=w.seat; f[9]=w.verb;
  }
  return static_cast<int>(r);
}
}  // namespace

#ifdef __ANDROID__
#include <jni.h>
// MECHANISM: JNI seat; signatures mirror the bridge above exactly.
extern "C" {
JNIEXPORT jlong JNICALL
Java_com_bleats_tritonal_Tritonal64_nativeEncode(JNIEnv* env, jclass, jintArray fields) {
  jint f[10]; env->GetIntArrayRegion(fields, 0, 10, f);
  int fi[10]; for (int i = 0; i < 10; ++i) fi[i] = f[i];
  uint64_t out = 0;
  return bridge_encode(fi, out) == 0 ? static_cast<jlong>(out) : -1;
}
JNIEXPORT jint JNICALL
Java_com_bleats_tritonal_Tritonal64_nativeDecode(JNIEnv* env, jclass, jlong word, jintArray fields) {
  int fi[10] = {0};
  int r = bridge_decode(static_cast<uint64_t>(word), fi);
  if (r == 0) { jint f[10]; for (int i = 0; i < 10; ++i) f[i] = fi[i];
                env->SetIntArrayRegion(fields, 0, 10, f); }
  return r;
}
JNIEXPORT jint JNICALL
Java_com_bleats_tritonal_Tritonal64_nativeDeviceGate(JNIEnv* env, jclass,
    jstring model, jboolean knox_spent, jboolean rooted) {
  const char* m = env->GetStringUTFChars(model, nullptr);
  auto g = tritonal::device_gate(m, knox_spent, rooted);
  env->ReleaseStringUTFChars(model, m);
  return static_cast<int>(g);
}
}  // extern "C"
#else
// MECHANISM: host stub — exercises the same bridge the JNI seat calls.
int main() {
  int f[10] = {66, 2, 8, 8191, 255, -8, 7, 0, 6, 5};
  uint64_t word = 0;
  if (bridge_encode(f, word) != 0) { std::puts("stub: encode refused"); return 1; }
  int back[10] = {0};
  if (bridge_decode(word, back) != 0) { std::puts("stub: decode refused"); return 1; }
  for (int i = 0; i < 10; ++i)
    if (back[i] != f[i]) { std::puts("stub: round-trip drift"); return 1; }
  std::printf("stub: word=%#018llx gate(SM-S166V)=%s\n",
              (unsigned long long)word,
              tritonal::device_gate_text(
                  tritonal::device_gate("SM-S166V", false, false)));
  return 0;
}
#endif
// 93 — Live, Love, and let Love, Live.
