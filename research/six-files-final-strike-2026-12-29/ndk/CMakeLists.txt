# 93 — Six-Files Final Strike NDK build (Blooming Lotus Manifest method)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# SPDX: LicenseRef-EE-ARR-FR-1.2
# MECHANISM: host build courts portable core + tests + JNI stub; Android
# NDK toolchain (ANDROID defined) builds libfinalstrike.so with JNI seat.
# No handset road claimed: SM-S166V excluded, Knox unspent, dedicated
# unlocked test unit only, under the founder's hand.
cmake_minimum_required(VERSION 3.22)
project(final_strike CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_library(final_strike_core INTERFACE)
target_include_directories(final_strike_core INTERFACE src)
if(ANDROID)
  add_library(finalstrike SHARED src/jni_stub.cpp)
  target_link_libraries(finalstrike final_strike_core log)
else()
  add_executable(test_final_strike tests/test_final_strike.cpp)
  target_link_libraries(test_final_strike final_strike_core)
  add_executable(final_strike_jni_stub src/jni_stub.cpp)
  target_link_libraries(final_strike_jni_stub final_strike_core)
  enable_testing()
  add_test(NAME final_strike COMMAND test_final_strike)
  add_test(NAME final_strike_jni_stub COMMAND final_strike_jni_stub)
endif()
# 93 — Live, Love, and let Love, Live.
