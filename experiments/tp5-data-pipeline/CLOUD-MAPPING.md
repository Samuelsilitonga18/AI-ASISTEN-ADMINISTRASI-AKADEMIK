# TP5 — Cloud Storage Mapping

## Tujuan

Membandingkan penyimpanan draft JSON lokal yang digunakan prototipe AdminKampus AI dengan opsi object storage cloud. Dokumen ini adalah pemetaan arsitektur; belum ada deployment atau pengujian cloud.

## Perbandingan

| Dimensi | Penyimpanan lokal saat ini | Object storage cloud (opsi) |
|---|---|---|
| Bentuk data | File JSON per draft | Object JSON per draft |
| Lokasi | `data/drafts/` | Bucket privat |
| Identitas | UUID sebagai nama file | UUID sebagai object key |
| Kontrol akses | Akses filesystem host | IAM/service account dan bucket policy |
| Durabilitas | Bergantung pada disk dan backup | Bergantung pada konfigurasi layanan |
| Skalabilitas | Terikat kapasitas satu host | Dikelola oleh penyedia layanan |
| Biaya | Perangkat dan disk | Kapasitas, request, transfer, redundansi, dan fitur |
| Status | Digunakan dan diuji lokal | Belum diuji |

## Contoh pemetaan

- Local path: `data/drafts/<draft_id>.json`
- Cloud object key yang direncanakan: `drafts/<draft_id>.json`
- Bucket harus privat; jangan membuat object publik.
- Backend menggunakan service identity dengan izin minimum untuk membaca dan menulis object pada prefix yang diperlukan.
- Secret dan credential disimpan di secret manager atau environment aman, bukan di Git.
- Terapkan lifecycle/retention policy dan backup sesuai kebutuhan.
- Hindari menyimpan data pribadi mahasiswa dalam eksperimen; gunakan data sintetis.

## Driver biaya

1. Kapasitas penyimpanan dan kelas storage.
2. Jumlah operasi PUT/GET/LIST.
3. Transfer data keluar (egress).
4. Replikasi, versioning, logging, dan backup.
5. Wilayah layanan dan lama retensi.

Tidak ada angka biaya yang dicantumkan karena belum ada provider, region, volume, dan pola request yang dipilih atau diukur.

## Risiko dan kontrol

- **Bucket publik tidak disengaja:** gunakan bucket privat dan policy eksplisit.
- **Credential bocor:** gunakan service identity berizin minimum dan rotasi credential.
- **Penghapusan/korupsi:** pertimbangkan versioning, backup, dan retention.
- **Akses lintas pengguna:** autentikasi dan otorisasi aplikasi tetap wajib; object storage tidak menggantikan authorization backend.
- **Kebocoran log:** jangan mencatat token, credential, atau isi data sensitif.

## Referensi resmi untuk implementasi lanjutan

- Amazon S3 User Guide: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
- Google Cloud Storage documentation: https://cloud.google.com/storage/docs

Kedua tautan merupakan dokumentasi resmi penyedia. Pemetaan ini bukan klaim bahwa aplikasi telah terhubung ke AWS atau Google Cloud.
