// 93
// DAMN NFO VIEWER — NDK / Vulkan seat (userspace hardware acceleration)
// XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: JNI bridge + Vulkan 1.1 instanced-quad renderer. The Java/
//   Kotlin seat owns the Surface and file/UART permissions; this seat
//   owns VkInstance/VkDevice/swapchain, a glyph-atlas texture, one
//   instance buffer re-uploaded for dirty rows only, and ONE
//   vkCmdDrawIndexed per frame. All parsing/planning is damn_nfo.hpp.
// DOCTRINE: Vulkan is the accelerator; Knox is the boundary. This file
//   calls NO Knox privileged API, NO root, NO bootloader, NO flashing
//   road. gate() runs first: SM-S166V is excluded, Knox-spent refused,
//   unknown seats chamber-only. Block the mouth, not the Vault.
// 93 — Live, Love, and let Love, Live.
#include "damn_nfo.hpp"

#ifdef __ANDROID__
#include <android/log.h>
#include <android/native_window.h>
#include <jni.h>
#include <vulkan/vulkan.h>
#include <vulkan/vulkan_android.h>
#define LOGI(...) __android_log_print(ANDROID_LOG_INFO, "DAMN", __VA_ARGS__)

namespace {
// MECHANISM: engine state; Vulkan handles are created in init_vulkan()
// on the test unit only — in the chamber this translation unit is
// syntax-checked with the host stub below, never linked to a device.
struct Engine {
  damn::Grid grid{80};
  damn::UartRing uart;
  damn::Verdict verdict = damn::Verdict::ChamberOnly;
  VkInstance instance = VK_NULL_HANDLE;
  VkDevice device = VK_NULL_HANDLE;
  VkQueue queue = VK_NULL_HANDLE;
  VkSwapchainKHR swapchain = VK_NULL_HANDLE;
  VkBuffer instance_buffer = VK_NULL_HANDLE;   // dirty-row uploads land here
  VkDeviceMemory instance_memory = VK_NULL_HANDLE;
  uint32_t instance_count = 0;
};
Engine g;

// MECHANISM: fail-closed gate BEFORE any Vulkan object exists. Reasoning:
// a boundary checked after device creation is a claim, not a boundary.
bool gate_first(JNIEnv* env, jstring model, jboolean knox_void,
                jboolean rooted, jboolean bl_locked) {
  const char* m = model ? env->GetStringUTFChars(model, nullptr) : "";
  damn::DeviceInfo d{m ? m : "", knox_void == JNI_TRUE,
                     rooted == JNI_TRUE, bl_locked == JNI_TRUE};
  g.verdict = damn::gate(d);
  if (model && m) env->ReleaseStringUTFChars(model, m);
  LOGI("gate: %s", damn::verdict_name(g.verdict));
  return g.verdict == damn::Verdict::AllowTestUnit;
}
}  // namespace

extern "C" {
// Returns verdict name; Java seat must not create a Surface unless
// ALLOW-TEST-UNIT. SM-S166V therefore never reaches Vulkan at all.
JNIEXPORT jstring JNICALL
Java_me_axone_damn_DamnEngine_nativeGate(JNIEnv* env, jobject,
    jstring model, jboolean knox_void, jboolean rooted, jboolean bl_locked) {
  gate_first(env, model, knox_void, rooted, bl_locked);
  return env->NewStringUTF(damn::verdict_name(g.verdict));
}
// Feed .nfo/ANSI bytes (file or UART drain — same road into the grid).
JNIEXPORT jint JNICALL
Java_me_axone_damn_DamnEngine_nativeFeed(JNIEnv* env, jobject, jbyteArray bytes) {
  if (g.verdict != damn::Verdict::AllowTestUnit) return -1;  // fail-closed
  jsize n = env->GetArrayLength(bytes);
  jbyte* p = env->GetByteArrayElements(bytes, nullptr);
  g.grid.feed(reinterpret_cast<const uint8_t*>(p), (size_t)n);
  env->ReleaseByteArrayElements(bytes, p, JNI_ABORT);
  auto plan = damn::plan_render(g.grid, /*dirty_only=*/true);
  g.instance_count = (uint32_t)plan.instances.size();
  // NDK seat (test unit): vkMapMemory(instance_memory) -> memcpy plan ->
  // vkUnmapMemory; record one vkCmdDrawIndexed(6, instance_count, 0,0,0)
  // with shaders/cell.vert + cell.frag; present. NOT-SEATED in chamber:
  // no device, no swapchain, no claim printed as measured. See MAGVS.
  g.grid.clear_dirty();
  return (jint)g.instance_count;
}
}  // extern "C"
#else
// Chamber stub: proves the header + gate compile on the host; the
// Android seat above is the only road to a GPU, and it is gated.
#include <cstdio>
int main() {
  std::printf("DAMN chamber stub — gate(SM-S166V)=%s gate(host)=%s\n",
      damn::verdict_name(damn::gate({"SM-S166V", false, false, true})),
      damn::verdict_name(damn::gate({"", false, false, true})));
  return 0;
}
#endif
// 93 — Live, Love, and let Love, Live.
