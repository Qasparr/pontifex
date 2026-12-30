// 93
// SLICE B NDK ENGINE — VULKAN MALI-GPV CAPABILITY PROBE (pure decision core)
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: no Vulkan headers, no device calls — a pure function from a
//   capability record (filled on-device by the JNI seat, or by hand in the
//   chamber) to a verdict: road (PanVK mesa vs ARM kbase proprietary),
//   workgroup plan, or fail-closed refusal with reasoning/proof/lift.
//   GPV is the inscriptional dress of GPU (V for U, infrastructure/Latin
//   scope, ordered 2026-10-25); the silicon seat is Mali-G68 / Exynos 1330.
// DOCTRINE: the VM has no Mali hardware and no /dev/kvm; runtime probe is
//   device-gated and printed honest. This core never claims a device it
//   has not seen. Knox is a boundary, never a renderer.
// 93 — Live, Love, and let Love, Live.
#pragma once
#include <cstdint>
#include <string>
#include <vector>
#include "common.hpp"

namespace engine {

enum class VkRoad { kUnknown, kPanVk, kKbase };
inline const char* road_name(VkRoad r) {
  switch (r) { case VkRoad::kPanVk: return "PanVK (mesa)"; 
               case VkRoad::kKbase: return "kbase (ARM proprietary)";
               default: return "unknown"; }
}

// Capability record: mirrors VkPhysicalDeviceProperties/Features fields the
// floor courts, without depending on Vulkan headers in the chamber.
struct VkCaps {
  std::string device_name;       // e.g. "Mali-G68" as reported on-device
  std::string driver_name;       // e.g. "PanVK" / "ARM" as reported
  uint32_t vendor_id = 0;        // ARM = 0x13B5
  uint32_t api_major = 0, api_minor = 0;   // VkPhysicalDeviceProperties.apiVersion
  bool shader_int64 = false;     // VkPhysicalDeviceFeatures.shaderInt64
  bool shader_int16 = false;
  uint32_t max_workgroup_invocations = 0;  // limits.maxComputeWorkGroupInvocations
  uint32_t max_workgroup_size_x = 0;
  uint32_t max_shared_memory = 0;          // limits.maxComputeSharedMemorySize
  uint32_t subgroup_size = 0;              // VkPhysicalDeviceSubgroupProperties
  uint32_t max_storage_buffer_range = 0;
  bool present = false;          // a device was actually enumerated
};

// House feature floor. Reasoning rides with every assignment:
struct VkFloor {
  uint32_t api_major = 1, api_minor = 1;   // subgroup ops + 16-bit storage road
  bool shader_int64 = true;                // parallel-sum int64 accumulator seat
  uint32_t workgroup_invocations = 512;    // tile raster 16x16=256, sum 512
  uint32_t shared_memory = 16384;          // tile depth+glyph staging
  uint32_t subgroup_size = 16;             // ballot/reduction width floor
};

struct VkVerdict {
  bool pass = false;
  VkRoad road = VkRoad::kUnknown;
  uint32_t tile_workgroup = 256;   // 16x16 tile raster
  uint32_t sum_workgroup = 512;    // parallel sum
  std::vector<Gate> gates;         // every refusal, proven or it is a CLAIM
};

inline bool contains_ci(const std::string& hay, const char* needle) {
  auto low = [](char c){ return char(c >= 'A' && c <= 'Z' ? c + 32 : c); };
  std::string h, n;
  for (char c : hay) h += low(c);
  for (const char* p = needle; *p; ++p) n += low(*p);
  return h.find(n) != std::string::npos;
}

inline VkVerdict vk_probe(const VkCaps& c, const VkFloor& floor = VkFloor{}) {
  VkVerdict v;
  auto fail = [&](std::string seat, std::string why, std::string proof,
                  std::string lift) {
    v.gates.push_back(refuse(std::move(seat), std::move(why),
                             std::move(proof), std::move(lift)));
  };
  if (!c.present) {
    fail("vk.probe.present",
         "no Vulkan device enumerated — runtime is device-gated",
         "chamber VM is x86_64 with no Mali hardware and no /dev/kvm; "
         "caps.present=false is the honest record, not a device claim",
         "run the JNI seat on an enrolled test unit and fill VkCaps from "
         "vkEnumeratePhysicalDevices");
    return v;  // fail closed: nothing else can be courted without a device
  }
  // Road selection: driver identity decides, never wishful naming.
  if (contains_ci(c.driver_name, "panvk") || contains_ci(c.driver_name, "mesa"))
    v.road = VkRoad::kPanVk;
  else if (contains_ci(c.driver_name, "arm") || c.vendor_id == 0x13B5)
    v.road = VkRoad::kKbase;
  else
    fail("vk.probe.road", "driver road not identified — refusing to guess",
         "driver_name='" + c.driver_name + "' vendor_id=" +
         std::to_string(c.vendor_id) + "; known roads are PanVK (mesa) "
         "and kbase (ARM proprietary)",
         "report the true driver_name/vendor from the device seat");
  if (c.api_major < floor.api_major ||
      (c.api_major == floor.api_major && c.api_minor < floor.api_minor))
    fail("vk.probe.api", "Vulkan API below house floor",
         "device api=" + std::to_string(c.api_major) + "." +
         std::to_string(c.api_minor) + " floor=" +
         std::to_string(floor.api_major) + "." + std::to_string(floor.api_minor),
         "a device/driver exposing the floor API, or a red-pen lowering "
         "of the floor with its reasoning");
  if (floor.shader_int64 && !c.shader_int64)
    fail("vk.probe.shaderInt64",
         "shaderInt64 absent — int64 parallel-sum seat cannot be seated",
         "VkPhysicalDeviceFeatures.shaderInt64=false against house floor "
         "requiring it for the 64-bit accumulator",
         "device/driver with shaderInt64, or seat the int32-pair fallback "
         "by red pen (not silently)");
  if (c.max_workgroup_invocations < floor.workgroup_invocations)
    fail("vk.probe.workgroup", "compute workgroup ceiling below floor",
         "maxComputeWorkGroupInvocations=" +
         std::to_string(c.max_workgroup_invocations) + " floor=" +
         std::to_string(floor.workgroup_invocations) +
         " (tile 256 + sum 512 seats)",
         "device meeting the floor, or re-tile the shaders by red pen");
  if (c.max_shared_memory < floor.shared_memory)
    fail("vk.probe.shared", "compute shared memory below tile staging need",
         "maxComputeSharedMemorySize=" + std::to_string(c.max_shared_memory) +
         " floor=" + std::to_string(floor.shared_memory),
         "device meeting the floor, or shrink the tile by red pen");
  if (c.subgroup_size < floor.subgroup_size)
    fail("vk.probe.subgroup", "subgroup width below reduction floor",
         "subgroupSize=" + std::to_string(c.subgroup_size) + " floor=" +
         std::to_string(floor.subgroup_size),
         "device meeting the floor, or seat a shared-memory reduction");
  v.pass = v.gates.empty();
  if (v.pass) {
    v.tile_workgroup = 256;
    v.sum_workgroup = floor.workgroup_invocations;
  }
  return v;
}
}  // namespace engine
