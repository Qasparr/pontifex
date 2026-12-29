// 93 — JNI seat, Six-Files Final Strike NDK build. Chamber stub on host;
// real JNI signatures under __ANDROID__ with the NDK toolchain.
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: exposes encode64/ennTone across the JNI boundary; no policy
// governor rides this layer — substrate measured, House root above.
// 93 — Live, Love, and let Love, Live.
#include "final_strike.hpp"
#ifdef __ANDROID__
#include <jni.h>
extern "C" JNIEXPORT jlong JNICALL
Java_com_bleats_finalstrike_Native_encode64(JNIEnv*, jclass, jint anchor,
    jint s0, jint i0, jint s1, jint i1, jint s2, jint i2) {
  using namespace final_strike;
  Vector v{uint8_t(anchor), {Scalar(uint16_t(s0), uint8_t(i0)),
                             Scalar(uint16_t(s1), uint8_t(i1)),
                             Scalar(uint16_t(s2), uint8_t(i2))}};
  return jlong(v.encode64());
}
extern "C" JNIEXPORT jint JNICALL
Java_com_bleats_finalstrike_Native_ennTone(JNIEnv*, jclass, jint index) {
  return final_strike::enn_tone(uint16_t(index));
}
#else
#include <cstdio>
int main() {
  using namespace final_strike;
  Vector v{1, {Scalar(432,255), Scalar(611,180), Scalar(864,90)}};
  std::printf("jni-stub chamber seat: word=0x%016llx tone432=%d\n",
              (unsigned long long)v.encode64(), enn_tone(432));
  return 0;
}
#endif
// 93 — Live, Love, and let Love, Live.
