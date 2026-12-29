# DAMN NFO Viewer — ASCII / ANSI / UART 2D · Vulkan-Knox NDK Engine

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.

Chamber build. **SM-S166V excluded by construction; Knox unspent.**
Vulkan is the accelerator (userspace instanced quads); Knox is the
boundary (fail-closed gate, no privileged API, no root, no bootloader).

## Build & court (chamber)
    g++ -std=c++17 -Wall -Wextra -O2 tests/test_damn_nfo.cpp -o /tmp/test_damn
    /tmp/test_damn            # 41/41 checks passed
    g++ -std=c++17 -O2 src/jni_vulkan.cpp -o /tmp/damn_stub && /tmp/damn_stub
    python3 build_plates_twelve.py   # 12 plates + contact, cmap missing=0
    python3 build_magvs_pdf.py       # Teacher's Edition PDF binding

## Seats
- `src/damn_nfo.hpp` — CP437, ANSI CSI/SGR, 2D grid, UART ring/frames,
  Vulkan render plan, device gate. Portable C++17, no Android headers.
- `src/jni_vulkan.cpp` — NDK/JNI Vulkan seat (test unit only) + chamber stub.
- `shaders/cell.vert` / `cell.frag` — instanced cell quad, 16-colour palette.
- `android/AndroidManifest.xml` — Vulkan + USB-host declared, not required.
- `samples/DAMN.nfo` — original CP437/ANSI sample.
- `MAGVS-TEACHERS-REVISION.md/.pdf` — the court. `plates/` — Twelve Tongues.
- `ANNOUNCEMENT-STAGED.md` — staged, not announced. Push staged, not pushed.

93 — Live, Love, and let Love, Live. $axoneme
