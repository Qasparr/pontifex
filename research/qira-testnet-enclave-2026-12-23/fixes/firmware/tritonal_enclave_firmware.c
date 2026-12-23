/* ═══════════════════════════════════════════════════════════════
 * TRITONAL_ENCLAVE_FIRMWARE.C — MANIFEST PACK/UNPACK, IMPLEMENTED
 * Tritonal Enclave fixes (Slice C), 2026-12-23.
 * "Method of Science, Aim of Religion."
 * XXIII day of December, Dies Mercurii, Sol in Capricorno,
 * Anno V:xii e.n. (2026 e.v.) — 93
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice).
 * Scientific Illuminism: Enterprise • Educational • Research & Development.
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
 * Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
 * All Rights Reserved, Without Prejudice. Right of claim hereby
 * reserved and coined under the authority of the Living Man.
 *
 * MECHANISM: bit-exact C twin of house firmware.py. Header12
 * (version4=1 anchor1 count4=9 reserved3=0) then 9 channels x
 * 84 bit MSB-first: id4 state4 version16 seed13 cell11
 * stratum2 anchor1 intensity8 flags8 crc16 parity1. CRC is
 * CRC-16/CCITT-FALSE over the 67 field bits as a 9-byte
 * big-endian integer (5 leading zero pad bits); parity is even over the 83 prior bits.
 * cube_address packs (anchor<<14)|(q<<12)|(x<<8)|(y<<4)|z, or
 * UINT64_MAX for seed13 > 8191 (refusal, never a wrapped seat).
 *
 * DOCTRINE: sealed firmware.h declared 3 functions implemented
 * nowhere (Slice A row 20, NOT-SEATED); house redo implemented
 * Python and HELD the C. This file seats the C chamber-side,
 * proven against the Python reference in tests. Hardware claim
 * still HELD until measured on a named unlocked test unit;
 * locked SM-S166V refused by construction, nothing here flashes.
 *
 * FOUR-ELEMENT: Inputs 9 validated channels + anchor.
 * Processes MSB-first pack, CRC/parity seal, verified unpack.
 * Outputs 96 bytes / exact inverse / -1 refusal.
 * Tolerances zero — any flipped bit fails CRC or parity.
 * ═══════════════════════════════════════════════════════════════ */
#include "tritonal_enclave_firmware.h"
#include <string.h>

/* MECHANISM: running MSB-first bit writer over the 96-byte frame. */
typedef struct { uint8_t *buf; size_t bitpos; } bitw_t;
static void put_bits(bitw_t *w, uint64_t value, int width)
{
    for (int i = width - 1; i >= 0; i--) {
        if ((value >> i) & 1u)
            w->buf[w->bitpos >> 3] |= (uint8_t)(0x80u >> (w->bitpos & 7));
        w->bitpos++;
    }
}
typedef struct { const uint8_t *buf; size_t bitpos; } bitr_t;
static uint64_t get_bits(bitr_t *r, int width)
{
    uint64_t v = 0;
    for (int i = 0; i < width; i++) {
        v = (v << 1) | ((r->buf[r->bitpos >> 3] >> (7 - (r->bitpos & 7))) & 1u);
        r->bitpos++;
    }
    return v;
}

/* CRC-16/CCITT-FALSE: poly 0x1021, init 0xFFFF, no reflection.
 * Check seat: "123456789" -> 0x29B1 (asserted in the test main). */
static uint16_t crc16(const uint8_t *data, size_t len)
{
    uint16_t crc = ENCLAVE_CRC_INIT;
    for (size_t i = 0; i < len; i++) {
        crc ^= (uint16_t)data[i] << 8;
        for (int b = 0; b < 8; b++)
            crc = (crc & 0x8000u) ? (uint16_t)((crc << 1) ^ ENCLAVE_CRC_POLY)
                                  : (uint16_t)(crc << 1);
    }
    return crc;
}

/* The 67 pre-CRC field bits as a 9-byte big-endian integer —
 * 5 leading zero pad bits, exactly Python's fields.to_bytes(9).
 * (Trailing pad was tried first and failed parity; marked.) */
static void field_bytes67(const enclave_channel_t *c, uint8_t out[9])
{
    memset(out, 0, 9);
    bitw_t w = { out, 5 };
    put_bits(&w, c->id, 4);        put_bits(&w, c->state, 4);
    put_bits(&w, c->version, 16);  put_bits(&w, c->seed13, 13);
    put_bits(&w, c->cell11, 11);   put_bits(&w, c->stratum2, 2);
    put_bits(&w, c->anchor1, 1);   put_bits(&w, c->intensity8, 8);
    put_bits(&w, c->flags8, 8);    /* 5 pad + 67 = 72 bits exact */
}

static int channel_valid(const enclave_channel_t *c)
{
    return c->id < ENCLAVE_CHANNELS && c->state < 16
        && c->seed13 < ENCLAVE_REGISTER_ENTRIES
        && c->cell11 < ENCLAVE_CUBE_CELLS      /* 1331..2047 refuse */
        && c->stratum2 < 4 && c->anchor1 < 2;
}

int enclave_pack_manifest(const enclave_channel_t ch[ENCLAVE_CHANNELS],
                          uint8_t anchor, uint8_t out[ENCLAVE_MANIFEST_BYTES])
{
    if (!ch || !out || anchor > 1) return -1;
    /* DOCTRINE: ids seat 0..8 exactly once; a doubled or missing
     * doublet is a broken axoneme, refused whole. */
    unsigned seen = 0;
    for (unsigned i = 0; i < ENCLAVE_CHANNELS; i++) {
        if (!channel_valid(&ch[i])) return -1;
        if (seen & (1u << ch[i].id)) return -1;
        seen |= 1u << ch[i].id;
    }
    memset(out, 0, ENCLAVE_MANIFEST_BYTES);
    bitw_t w = { out, 0 };
    put_bits(&w, ENCLAVE_HEADER_VERSION, 4);
    put_bits(&w, anchor, 1);
    put_bits(&w, ENCLAVE_CHANNELS, 4);
    put_bits(&w, 0, 3);                        /* reserved seat */
    for (unsigned id = 0; id < ENCLAVE_CHANNELS; id++) {
        const enclave_channel_t *c = NULL;
        for (unsigned i = 0; i < ENCLAVE_CHANNELS; i++)
            if (ch[i].id == id) c = &ch[i];
        uint8_t fb[9]; field_bytes67(c, fb);
        uint16_t crc = crc16(fb, 9);
        /* Parity over the 83 bits before it: fields67 + crc16. */
        unsigned ones = 0;
        bitr_t r = { fb, 5 };
        for (int i = 0; i < 67; i++) ones += (unsigned)get_bits(&r, 1);
        for (int i = 0; i < 16; i++) ones += (crc >> i) & 1u;
        bitr_t fr = { fb, 5 };
        for (int i = 0; i < 67; i++) put_bits(&w, get_bits(&fr, 1), 1);
        put_bits(&w, crc, 16);
        put_bits(&w, ones & 1u, 1);            /* even parity seat */
    }
    return (w.bitpos == ENCLAVE_MANIFEST_BYTES * 8u) ? 0 : -1;
}

int enclave_unpack_manifest(const uint8_t in[ENCLAVE_MANIFEST_BYTES],
                            enclave_channel_t ch[ENCLAVE_CHANNELS],
                            uint8_t *anchor)
{
    if (!in || !ch || !anchor) return -1;
    bitr_t r = { in, 0 };
    if (get_bits(&r, 4) != ENCLAVE_HEADER_VERSION) return -1;
    *anchor = (uint8_t)get_bits(&r, 1);
    if (get_bits(&r, 4) != ENCLAVE_CHANNELS) return -1;
    if (get_bits(&r, 3) != 0) return -1;       /* reserved must be 0 */
    for (unsigned id = 0; id < ENCLAVE_CHANNELS; id++) {
        uint8_t fb[9]; memset(fb, 0, 9);
        bitw_t fw = { fb, 5 };   /* leading-pad seat, as pack */
        unsigned ones = 0;
        for (int i = 0; i < 67; i++) {
            uint64_t bit = get_bits(&r, 1);
            ones += (unsigned)bit; put_bits(&fw, bit, 1);
        }
        uint16_t crc = (uint16_t)get_bits(&r, 16);
        for (int i = 0; i < 16; i++) ones += (crc >> i) & 1u;
        if (get_bits(&r, 1) != (ones & 1u)) return -1;   /* parity */
        if (crc16(fb, 9) != crc) return -1;              /* CRC seal */
        bitr_t fr = { fb, 5 };
        ch[id].id = (uint8_t)get_bits(&fr, 4);
        ch[id].state = (uint8_t)get_bits(&fr, 4);
        ch[id].version = (uint16_t)get_bits(&fr, 16);
        ch[id].seed13 = (uint16_t)get_bits(&fr, 13);
        ch[id].cell11 = (uint16_t)get_bits(&fr, 11);
        ch[id].stratum2 = (uint8_t)get_bits(&fr, 2);
        ch[id].anchor1 = (uint8_t)get_bits(&fr, 1);
        ch[id].intensity8 = (uint8_t)get_bits(&fr, 8);
        ch[id].flags8 = (uint8_t)get_bits(&fr, 8);
        if (ch[id].id != id || !channel_valid(&ch[id])) return -1;
    }
    return 0;   /* Pallor gate: nothing returns half-verified */
}

uint64_t enclave_cube_address(uint16_t seed13)
{
    if (seed13 >= ENCLAVE_REGISTER_ENTRIES) return UINT64_MAX;
    /* MECHANISM: anchor = bit12; offset wraps 11^3 thrice + 103. */
    uint32_t anchor = seed13 >> 12, offset = seed13 & 4095u;
    uint32_t q = offset / ENCLAVE_CUBE_CELLS;
    uint32_t cell = offset % ENCLAVE_CUBE_CELLS;
    uint32_t x = cell / 121, y = (cell / 11) % 11, z = cell % 11;
    return (anchor << 14) | (q << 12) | (x << 8) | (y << 4) | z;
}

/* Colophon: house fixes 2026-12-23; sealed repo untouched.
 * Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live. */
