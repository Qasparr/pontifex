# 93 — DAMN NFO Viewer build (chamber + NDK seats)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# SPDX: LicenseRef-EE-ARR-FR-1.2
# MECHANISM: host build courts the core + tests; Android/NDK build adds
# the Vulkan JNI seat. No Gradle road is claimed in the chamber.
cmake_minimum_required(VERSION 3.22)
project(damn_nfo CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_library(damn_core INTERFACE)
target_include_directories(damn_core INTERFACE src)
if(ANDROID)
  add_library(damn SHARED src/jni_vulkan.cpp)
  target_link_libraries(damn damn_core vulkan android log)
else()
  add_executable(test_damn_nfo tests/test_damn_nfo.cpp)
  target_link_libraries(test_damn_nfo damn_core)
  add_executable(damn_chamber_stub src/jni_vulkan.cpp)
  target_link_libraries(damn_chamber_stub damn_core)
  enable_testing()
  add_test(NAME damn_nfo COMMAND test_damn_nfo)
endif()
# 93 — Live, Love, and let Love, Live.
