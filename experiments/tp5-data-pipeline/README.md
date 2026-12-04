# TP5 — Pipeline Data dan Draft AI yang Persisten

## 1. Ringkasan

TP5 mengembangkan prototipe AdminKampus AI untuk memuat dokumen simulasi, mengirim konteks dokumen ke model lokal Ollama, memvalidasi jawaban, dan menyimpan hasil sebagai draft JSON yang dapat dibaca kembali.

**Penting:** dokumen sumber yang digunakan adalah data simulasi, bukan kebijakan resmi Universitas Prima Indonesia (UNPRI). Implementasi ini menggunakan context injection dari dokumen yang dipilih; belum merupakan retrieval-augmented generation (RAG) otomatis berbasis vector database.

## 2. Arsitektur

```text
Browser / Static UI
       |
       v
FastAPI
       |
       +--> Validasi request dan source_version
       |
       +--> Manifest JSON --> Source TXT
       |
       +--> Susun prompt dengan konteks dokumen
       |
       +--> Ollama (qwen2.5:3b)
       |
       +--> Validasi struktur dan isi respons
       |
       +--> Simpan draft JSON ke data/drafts/
       |
       v
Respons API (draft_id dan metadata)
```

## 3. Struktur direktori

```text
tp5-data-pipeline/
├── data/
│   ├── drafts/
│   ├── manifests/
│   └── sources/
├── evidence/
├── src/
│   └── main.py
├── static/
│   ├── index.html
│   └── logo-adminkampus-ai.svg
├── tests/
└── requirements.txt
```

Folder `evidence/` dan `tests/` tersedia, tetapi belum berisi file pada saat dokumentasi ini dibuat.

## 4. Dokumen dan versioning

| Document ID | Versi | Sumber | Status |
|---|---:|---|---|
| DOC-ADM-001 | 1 | `layanan-surat-aktif-v1.txt` | Simulasi |
| DOC-ADM-001 | 2 | `layanan-surat-aktif-v2.txt` | Simulasi |

Versi 2 menambahkan persyaratan melampirkan bukti identitas mahasiswa, tahap verifikasi dokumen identitas, dan penyesuaian alur pemeriksaan sebelum pembuatan surat. Versi sumber dipilih melalui field `source_version` pada request chat.

Manifest menyimpan metadata seperti `document_id`, `source_version`, judul, nama file, status, dan penanda bahwa dokumen bukan kebijakan resmi.

## 5. API

### `GET /api/health`
Memeriksa status backend dan nama model.

### `POST /api/chat`
Contoh request:

```json
{
  "question": "Apa saja persyaratan simulasi untuk mengajukan surat keterangan aktif mahasiswa?",
  "source_version": 1
}
```

Backend memvalidasi origin, memuat manifest dan sumber berdasarkan versi, mengirim konteks ke Ollama, memvalidasi respons, lalu menyimpan draft.

### `GET /api/drafts/{draft_id}`
Membaca draft berdasarkan UUID. Respons draft mencakup:
- `draft_id`
- `document_id`
- `source_version`
- `question`
- `content`
- `model`
- `status`
- `created_at`

## 6. Penyimpanan draft

Draft disimpan sebagai file JSON di `data/drafts/`. Penamaan file menggunakan UUID. Penulisan dilakukan melalui file sementara yang kemudian di-rename menjadi file final untuk mengurangi risiko file final tertulis sebagian.

Penyimpanan lokal ini cukup untuk demonstrasi prototipe dan pengujian persistensi setelah proses backend dimulai ulang. Ini bukan rancangan penyimpanan multi-instance atau multi-user untuk produksi.

## 7. Instalasi dan menjalankan

Dari folder `experiments/tp5-data-pipeline`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Pastikan Ollama berjalan dan model `qwen2.5:3b` tersedia. Konfigurasi rahasia lokal disimpan di `.env`; jangan commit file tersebut.

Jalankan backend:

```powershell
python -m uvicorn src.main:app --reload
```

Buka:
- Frontend: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/api/health`

## 8. Keamanan dan batasan

- `.env` tidak boleh dimasukkan ke repository.
- Dokumen yang digunakan merupakan data simulasi.
- `TrustedHostMiddleware` membatasi host yang diterima.
- Endpoint chat memeriksa same-origin.
- Validasi nama file manifest mencegah path traversal pada pemuatan sumber.
- UUID draft divalidasi sebelum nama file dibentuk.
- **Belum ada autentikasi dan otorisasi pemilik draft.** Jangan mengekspos prototipe ke jaringan publik atau menyimpan data pribadi/rahasia.
- Tambahkan rate limiting, autentikasi, otorisasi, pembatasan ukuran, dan penyimpanan yang aman untuk penggunaan produksi.

## 9. Cloud mapping

Implementasi yang diuji menggunakan penyimpanan file lokal. Pemetaan ke object storage cloud (misalnya Amazon S3 atau Google Cloud Storage) merupakan rancangan lanjutan, bukan deployment cloud yang telah diuji.

| Aspek | Lokal saat ini | Object storage cloud (rencana) |
|---|---|---|
| Penyimpanan | File JSON di disk proyek | Bucket/object |
| Akses | Proses backend lokal | IAM/service account dan policy |
| Durabilitas | Bergantung pada disk/backup lokal | Bergantung pada konfigurasi layanan |
| Skalabilitas | Terbatas pada host lokal | Dapat diskalakan sesuai layanan |
| Biaya | Disk dan perangkat lokal | Storage, request, transfer, dan fitur tambahan |
| Status | Diimplementasikan | Belum diuji/deploy |

Biaya cloud bergantung pada kapasitas data, jumlah operasi baca/tulis, transfer data, wilayah, redundansi, dan kebijakan retensi. Tidak ada biaya aktual yang diukur pada eksperimen ini.

## 10. Pengembangan berikutnya

1. Menambahkan automated tests untuk validasi dokumen, kegagalan model, dan akses.
2. Menambahkan autentikasi dan otorisasi draft.
3. Menambahkan backup dan kebijakan retensi.
4. Menguji object storage cloud dengan data sintetis.
5. Mengembangkan retrieval otomatis dan evaluasi kualitas jawaban.
