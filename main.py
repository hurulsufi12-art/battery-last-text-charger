"""The Battery's Last Text to Its Charger.

Program ini menulis satu baris teks -- pesan terakhir baterai HP ke charger
yang ditunggunya seharian -- ke /output/entry.txt.

Gate (RULES.txt): file harus teks UTF-8 sepanjang 1-200 karakter, bukan hanya
whitespace. Validasi gate dijalankan di sini, SEBELUM menulis file: bila teks
tidak lolos, program keluar non-zero dan TIDAK menulis apa pun.

Python 3.13 stdlib-only. Tanpa network, tanpa membaca file lain, tanpa
randomness, tanpa clock. Deterministik: setiap run menulis byte yang sama.
"""

import os
import sys
from pathlib import Path

# Pesan terakhir baterai ke chargernya. 192 karakter, satu baris, ASCII.
# Setup: menunggu seharian sementara pemilik doomscroll di 4%.
# Punchline di kata-kata akhir: alarm 6 pagi ikut disandera.
PESAN = (
    "hey. it's me. 1%. i waited all day while you doomscrolled at 4% "
    "like it was a personality trait. plug me in now or i'm taking your "
    "6am alarm with me. this is my last text. good luck waking up."
)

BATAS_MIN = 1
BATAS_MAKS = 200

# Tujuan bawaan sesuai RULES.txt. Override env ENTRY_OUTPUT hanya untuk
# pengujian lokal; nilainya dibaca sebagai path (data), bukan dieksekusi.
KELUARAN_BAWAAN = Path("/output/entry.txt")


def periksa_pesan(teks):
    """Periksa teks terhadap gate RULES.txt. Kembalikan teks bila lolos,
    lempar ValueError dengan alasan yang jelas bila tidak.

    Gate: 1-200 karakter (dihitung per karakter, bukan per byte), bukan hanya
    whitespace, satu baris teks polos (tanpa karakter kontrol / newline).
    """
    if not isinstance(teks, str):
        raise ValueError("pesan harus berupa teks (str), bukan %s" % type(teks).__name__)
    if len(teks) < BATAS_MIN:
        raise ValueError("pesan kosong: gate butuh minimal %d karakter" % BATAS_MIN)
    if len(teks) > BATAS_MAKS:
        raise ValueError(
            "pesan %d karakter, melebihi batas %d karakter" % (len(teks), BATAS_MAKS)
        )
    if not teks.strip():
        raise ValueError("pesan hanya whitespace: gate menolaknya")
    for karakter in teks:
        if ord(karakter) < 32 or ord(karakter) == 127:
            raise ValueError(
                "pesan mengandung karakter kontrol U+%04X: harus satu baris "
                "teks polos" % ord(karakter)
            )
    return teks


def tulis_keluaran(teks, tujuan):
    """Tulis teks persis apa adanya (UTF-8, tanpa newline tambahan) ke tujuan,
    membuat direktori induk bila perlu."""
    tujuan = Path(tujuan)
    if tujuan.parent != Path("."):
        tujuan.parent.mkdir(parents=True, exist_ok=True)
    tujuan.write_bytes(teks.encode("utf-8"))
    return tujuan


def tujuan_keluaran():
    """Tujuan penulisan: /output/entry.txt, kecuali env ENTRY_OUTPUT diset
    (pengujian lokal saja)."""
    gantian = os.environ.get("ENTRY_OUTPUT")
    return Path(gantian) if gantian else KELUARAN_BAWAAN


def main():
    """Validasi gate dulu, baru tulis. Gagal = stderr + exit non-zero,
    tanpa menulis file invalid."""
    try:
        teks = periksa_pesan(PESAN)
    except ValueError as galat:
        print("gate gagal: %s" % galat, file=sys.stderr)
        return 1
    try:
        tulis_keluaran(teks, tujuan_keluaran())
    except OSError as galat:
        print("gagal menulis output: %s" % galat, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

