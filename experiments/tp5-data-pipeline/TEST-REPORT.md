# TP5 — Test Report

## Status dan aturan pelaporan

Laporan ini membedakan pengujian yang sudah diamati dari yang belum dijalankan atau belum memiliki bukti. Jangan mengubah status menjadi PASS tanpa menjalankan skenario dan menyimpan bukti.

## Matriks enam pengujian

| ID | Skenario | Hasil yang diharapkan | Status berdasarkan bukti yang tersedia |
|---|---|---|---|
| TC-01 | Pertanyaan valid dengan source version 1 | Chat berhasil, jawaban tervalidasi, draft tersimpan | **PASS — teramati**: POST `/api/chat` menghasilkan 200 dan draft JSON dibuat |
| TC-02 | Input tidak didukung / source version tidak valid | Request ditolak dengan status validasi yang sesuai | **BELUM DIUJI** |
| TC-03 | Ollama tidak tersedia atau gagal menghasilkan respons | Backend mengembalikan error terkontrol; tidak membuat draft sukses | **BELUM DIUJI** |
| TC-04 | Restart backend lalu baca draft yang sama | Draft tetap dapat dibaca dengan metadata yang sama | **DILAPORKAN SUDAH DICEK** oleh pengembang; simpan screenshot/log sebagai bukti |
| TC-05 | Memilih source version 1 dan 2 | Metadata draft mencatat versi yang dipilih; konteks mengikuti sumber versi tersebut | **BELUM ADA BUKTI UJI**; kedua file sumber dan manifest tersedia |
| TC-06 | Akses tidak sah / origin tidak sesuai | Request ditolak atau akses dibatasi | **BELUM DIUJI**; implementasi same-origin pada chat bukan pengganti autentikasi |

## Bukti yang telah diamati

- `POST /api/chat` menghasilkan HTTP 200.
- Respons chat menyertakan `draft_id` dan status draft `pending_review`.
- File JSON dengan UUID yang sama terlihat di `data/drafts/`.
- `GET /api/drafts/{draft_id}` berhasil menghasilkan HTTP 200 dan mengembalikan isi draft.

Simpan screenshot Swagger dan terminal ke folder `evidence/` sebelum pengumpulan.

## Contoh prosedur pengujian ulang

1. Buka `http://127.0.0.1:8000/docs`.
2. Jalankan `POST /api/chat` dengan pertanyaan simulasi dan `source_version: 1`.
3. Salin `draft_id` dari respons.
4. Jalankan `GET /api/drafts/{draft_id}` dan pastikan HTTP 200.
5. Restart Uvicorn, lalu jalankan GET dengan UUID yang sama.
6. Catat status, hasil aktual, waktu respons bila diukur, dan screenshot.

## Batasan evaluasi

Belum ada automated test di folder `tests/` pada saat audit. Hasil di atas merupakan pengujian manual yang dilaporkan/diamati, bukan hasil test suite otomatis. Jangan mengklaim enam pengujian seluruhnya lulus.
