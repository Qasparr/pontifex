// 93
// SVDOSV — KNOX NDK REGISTRY (portable C++17 core, JNI seat)
// XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
//
// MECHANISM: header-only mirror of svdosv_registry.py — same seats,
// same ordinal weights recomputed at compile time, same Knox gate.
// The gate is a boundary, never an accelerator: SM-S166V excluded by
// construction, Knox-spent refused, only a dedicated unlocked
// SM-A166B/E/M test unit may ALLOW. No signing road exists here.
// DOCTRINE: HEX 37 + LEX 41 = QAPTAIN 78; LVX 58 = XVL 58;
// HEX LEX LVX XVL LVX C sums to 255, the full byte.
// 93 — Live, Love, and let Love, Live.
#pragma once

#include <array>
#include <cstdint>
#include <string_view>

namespace svdosv {

constexpr int ordinal(std::string_view w) {
    int t = 0;
    for (char c : w) {
        if (c >= 'A' && c <= 'Z') t += c - 'A' + 1;
        else if (c >= 'a' && c <= 'z') t += c - 'a' + 1;
    }
    return t;
}

struct Seat {
    std::string_view key;
    std::string_view long_form;
    std::string_view shorthand;
    int long_weight;
    int short_weight;
};

inline constexpr std::array<Seat, 17> kSeats{{
    {"VISVAL", "VISUALA", "VISVAL", 85, 85},
    {"SVDOSV", "SUDOSU", "SVDOSV", 99, 101},
    {"QAPTAIN", "CAPTAIN", "QAPTAIN", 64, 78},
    {"HEX", "HEX", "HEX", 37, 37},
    {"LEX", "LEX", "LEX", 41, 41},
    {"LVX", "LVX", "LVX", 58, 58},
    {"XVL", "XVL", "XVL", 58, 58},
    {"C", "C", "C", 3, 3},
    {"XEL", "XEL", "XEL", 41, 41},
    {"GEL", "GEL", "GEL", 24, 24},
    {"LES", "LES", "LES", 36, 36},
    {"KNOX", "KNOX", "KNOX", 64, 64},
    {"NDK", "NDK", "NDK", 29, 29},
    {"REGISTRY", "REGISTRY", "REGISTRY", 121, 121},
    {"LEDGER", "LEDGER", "LEDGER", 51, 51},
    {"SHORTHAND", "SHORTHAND", "SHORTHAND", 107, 107},
    {"LONGLEGGED", "LONGLEGGED", "LONGLEGGED", 88, 88},
}};

constexpr bool seats_sound() {
    for (const Seat& s : kSeats) {
        if (ordinal(s.long_form) != s.long_weight) return false;
        if (ordinal(s.shorthand) != s.short_weight) return false;
    }
    return true;
}
static_assert(seats_sound(), "every seat recomputed, none asserted bare");
static_assert(ordinal("HEX") + ordinal("LEX") == ordinal("QAPTAIN"),
              "HEX + LEX = QAPTAIN 78");
static_assert(ordinal("LVX") == ordinal("XVL"), "mirror weighs the same");
static_assert(ordinal("HEX") + ordinal("LEX") + ordinal("LVX") +
                  ordinal("XVL") + ordinal("LVX") + ordinal("C") == 255,
              "the founder sequence sums to the full byte");
static_assert(ordinal("XEL") + ordinal("LEX") !=
                  ordinal("GEL") - ordinal("LES"),
              "the equation fails literally; the fail is proofed");

enum class Gate { kAllow, kRefuseHandset, kRefuseKnoxSpent, kRefuseNoSeat };

constexpr Gate knox_gate(std::string_view model, bool knox_spent,
                         bool unlocked) {
    if (model == "SM-S166V") return Gate::kRefuseHandset;
    if (knox_spent) return Gate::kRefuseKnoxSpent;
    if (unlocked && (model == "SM-A166B" || model == "SM-A166E" ||
                     model == "SM-A166M"))
        return Gate::kAllow;
    return Gate::kRefuseNoSeat;
}

static_assert(knox_gate("SM-S166V", false, true) == Gate::kRefuseHandset,
              "founder handset excluded by construction");
static_assert(knox_gate("SM-A166B", false, true) == Gate::kAllow,
              "dedicated unlocked test unit may seat");
static_assert(knox_gate("SM-A166B", true, true) ==
                  Gate::kRefuseKnoxSpent,
              "spent vault never seats");

}  // namespace svdosv
// 93 — Live, Love, and let Love, Live.
