/* ═══════════════════════════════════════════════════════════════
 * TRITONAL_ENCLAVE_FIRMWARE.H — CONTROL LAYER, HOUSE REDO
 * Tritonal Enclave, house redo (Slice C), 2026-12-23.
 *
 * "Method of Science, Aim of Religion."
 * XXIII day of December, Dies Mercurii, Sol in Capricorno,
 * Anno V:xii e.n. (2026 e.v.) — 93
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice).
 * Scientific Illuminism: Enterprise • Educational •
 * Research & Development.
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
 * Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
 * All Rights Reserved, Without Prejudice. Right of claim hereby
 * reserved and coined under the authority of the Living Man.
 *
 * MECHANISM: 9 channels x 84 bits = 756 (codon756 frame) plus a
 * 12-bit header = 768 bits = 96 bytes, MSB-first throughout.
 * Channel fields: id4 state4 version16 seed13 cell11 stratum2
 * anchor1 intensity8 flags8 crc16 parity1 = 84 exact.
 *
 * DOCTRINE — seated where the sealed header was unbuildable:
 * CRC is CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF) over the
 * 67 field bits zero-padded MSB-first to 9 bytes; parity is
 * even parity over the preceding 83 bits; header is
 * version4(=1) anchor1 channels4(=9) reserved3(=0). These are
 * HOUSE definitions. The Python reference (firmware.py)
 * implements pack/unpack entire; the C implementation is
 * seated beside this header in fixes/firmware/ (2026-12-23),
 * proven bit-exact against Python — and still no
 * hardware claim is made. Locked SM-S166V is refused by
 * construction; flashing seats only named unlocked test units.
 *
 * FOUR-ELEMENT CONTENT TEST:
 *   Inputs: 9 validated channels + anchor bit.
 *   Processes: MSB-first pack, CRC/parity seal, verified unpack.
 *   Outputs: 96-byte manifest; exact inverse or refusal (-1).
 *   Tolerances: zero — any flipped bit fails CRC or parity.
 * ═══════════════════════════════════════════════════════════════ */
#ifndef TRITONAL_ENCLAVE_FIRMWARE_H
#define TRITONAL_ENCLAVE_FIRMWARE_H
#include <stdint.h>
#include <stddef.h>

#define ENCLAVE_REGISTER_ENTRIES   8192u
#define ENCLAVE_CUBE_CELLS         1331u   /* 11^3 */
#define ENCLAVE_CHANNELS           9u      /* axoneme outer doublets */
#define ENCLAVE_CENTRAL_PAIR       2u      /* stated seat, no channel */
#define ENCLAVE_CHANNEL_BITS       84u     /* 14 codons x 6 bit */
#define ENCLAVE_MANIFEST_BITS      756u    /* 9 x 84, codon756 frame */
#define ENCLAVE_HEADER_BITS        12u     /* version4 anchor1 count4 rsvd3 */
#define ENCLAVE_MANIFEST_BYTES     96u     /* (12 + 756) / 8 */
#define ENCLAVE_HEADER_VERSION     1u
#define ENCLAVE_AUG_MAGIC6         0x23u   /* A=10 U=00 G=11 -> 100011 */
#define ENCLAVE_WORD_BITS          64u
#define ENCLAVE_CRC_POLY           0x1021u /* CRC-16/CCITT-FALSE */
#define ENCLAVE_CRC_INIT           0xFFFFu

/* Compile-time proofs of the arithmetic seats. */
_Static_assert(ENCLAVE_CHANNELS * ENCLAVE_CHANNEL_BITS
               == ENCLAVE_MANIFEST_BITS, "9 x 84 = 756");
_Static_assert(ENCLAVE_HEADER_BITS + ENCLAVE_MANIFEST_BITS
               == ENCLAVE_MANIFEST_BYTES * 8u, "12 + 756 = 768");
_Static_assert(4u + 4u + 16u + 13u + 11u + 2u + 1u + 8u + 8u
               + 16u + 1u == ENCLAVE_CHANNEL_BITS,
               "channel fields sum to 84");

/* One register entry. 8192 entries x 8 bytes = 64 KiB table.
 * seed13's bit 12 is the register gate; cell11 seats 0..1330
 * (values 1331..2047 name no cube cell and must refuse). */
typedef struct {
    uint16_t seed13;      /* 0..8191, gate is bit 12 */
    uint16_t cell11;      /* 0..1330 cube cell */
    uint8_t  stratum2;    /* 0..3; stratum 3 seats 103 cells */
    uint8_t  intensity8;
    uint16_t colovr16;    /* packed register colour R4|G5|B4 + pad */
} enclave_entry_t;
_Static_assert(sizeof(enclave_entry_t) == 8u,
               "register entry is 8 bytes; padding is explicit");

/* Channel fields before packing (packed form: see header). */
typedef struct {
    uint8_t  id;          /* 0..8 subsystem channel, each once */
    uint8_t  state;       /* 0..15 */
    uint16_t version;
    uint16_t seed13;      /* 0..8191 */
    uint16_t cell11;      /* 0..1330 */
    uint8_t  stratum2;    /* 0..3 */
    uint8_t  anchor1;     /* 0..1 */
    uint8_t  intensity8;
    uint8_t  flags8;
} enclave_channel_t;

typedef enum {
    ENCLAVE_GATE_MARS_ENTER = 0,    /* write / update path */
    ENCLAVE_GATE_PALLOR_REFLECT = 1 /* verify / rollback path */
} enclave_gate_t;

/* Interface spec. Reference implementation: firmware.py in this
 * house package (pack_manifest / unpack_manifest / cube_address),
 * tested entire. C implementation seated 2026-12-23 in
 * tritonal_enclave_firmware.c; hardware HELD until measured
 * on device; return 0 on success, -1 on any refusal — never a
 * partial manifest, never a half-verified channel set. */
int enclave_pack_manifest(const enclave_channel_t ch[ENCLAVE_CHANNELS],
                          uint8_t anchor, uint8_t out[ENCLAVE_MANIFEST_BYTES]);
int enclave_unpack_manifest(const uint8_t in[ENCLAVE_MANIFEST_BYTES],
                            enclave_channel_t ch[ENCLAVE_CHANNELS], uint8_t *anchor);
uint64_t enclave_cube_address(uint16_t seed13); /* anchor,stratum,x,y,z */

#endif

/* ── Colophon ───────────────────────────────────────────────────
 * House redo, Slice C, 2026-12-23. Sealed source read as text
 * only, never executed, never modified.
 * Method of Science. Aim of Religion.
 * 93 — Live, Love, and let Love, Live. */
