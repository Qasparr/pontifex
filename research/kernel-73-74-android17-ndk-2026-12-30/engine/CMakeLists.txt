# 93
# SLICE B NDK ENGINE — BUILD COURT (host + NDK arm64-v8a android-37)
# XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
# MECHANISM: one source, two courts. Host: cmake -B build-host && cmake
#   --build build-host && ./build-host/test_engine. NDK: cmake -B build-ndk
#   -DCMAKE_TOOLCHAIN_FILE=$NDK/build/cmake/android.toolchain.cmake
#   -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-37 (NDK r30 seats
#   aarch64-linux-android37-clang++; if a future NDK drops it, the highest
#   supported platform is printed honest, never silently substituted).
#   Shaders compile via NDK glslc when -DGLSLC=<path> is given.
# DOCTRINE: compile+validate only. No flash, no root, Knox unspent.
# 93 — Live, Love, and let Love, Live.
cmake_minimum_required(VERSION 3.22)
project(slice_b_ndk_engine CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_compile_options(-Wall -Wextra -Werror)

add_library(engine_core STATIC src/engine.cpp)
target_include_directories(engine_core PUBLIC include)

add_executable(engine_probe tools/probe_main.cpp)
target_link_libraries(engine_probe PRIVATE engine_core)

add_executable(test_engine tests/test_engine.cpp)
target_link_libraries(test_engine PRIVATE engine_core)
enable_testing()
add_test(NAME slice_b_court COMMAND test_engine)

# Shader court: glslc (NDK shader-tools) -> SPIR-V, spirv-val if seated.
if(DEFINED GLSLC AND EXISTS "${GLSLC}")
  foreach(shader tile_raster parallel_sum)
    add_custom_command(
      OUTPUT ${CMAKE_BINARY_DIR}/${shader}.spv
      COMMAND ${GLSLC} -O ${CMAKE_SOURCE_DIR}/shaders/${shader}.comp
              -o ${CMAKE_BINARY_DIR}/${shader}.spv
      DEPENDS ${CMAKE_SOURCE_DIR}/shaders/${shader}.comp
      COMMENT "glslc ${shader}.comp -> SPIR-V")
    add_custom_target(shader_${shader} ALL
      DEPENDS ${CMAKE_BINARY_DIR}/${shader}.spv)
  endforeach()
else()
  message(STATUS "GLSLC not seated: shaders not compiled in this court "
                 "(pass -DGLSLC=<ndk>/shader-tools/<host>/glslc)")
endif()
