# 93 — Tritonal 64-bit / REBIS / NDK build (chamber + NDK seats, Slice C)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# SPDX: LicenseRef-EE-ARR-FR-1.2
# MECHANISM: host build courts the portable core + tests + JNI stub;
# Android/NDK build (ANDROID defined by the toolchain file) builds the
# shared library with the JNI seat. No Gradle road is claimed here,
# and no handset road at all: SM-S166V excluded, Knox unspent, test
# variants SM-A166B/E/M only, under the founder's hand.
cmake_minimum_required(VERSION 3.22)
project(tritonal64 CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_library(tritonal_core INTERFACE)
target_include_directories(tritonal_core INTERFACE src)
if(ANDROID)
  add_library(tritonal SHARED src/jni_stub.cpp)
  target_link_libraries(tritonal tritonal_core log)
else()
  add_executable(test_tritonal64 tests/test_tritonal64.cpp)
  target_link_libraries(test_tritonal64 tritonal_core)
  add_executable(tritonal_jni_stub src/jni_stub.cpp)
  target_link_libraries(tritonal_jni_stub tritonal_core)
  enable_testing()
  add_test(NAME tritonal64 COMMAND test_tritonal64)
  add_test(NAME tritonal_jni_stub COMMAND tritonal_jni_stub)
endif()
# 93 — Live, Love, and let Love, Live.
