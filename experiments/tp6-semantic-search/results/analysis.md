# TP6 - Analisis Eksperimen Semantic Search

## 1. Konfigurasi Eksperimen

- Jumlah dokumen: 12
- Jumlah query: 10
- Top-K: 3
- Pengulangan setiap query: 5 kali
- Metode baseline: TF-IDF
- Metode eksperimen: intfloat/multilingual-e5-small
- Dataset: sintetis, bukan dokumen resmi universitas

## 2. Hasil Pengukuran

| Metrik | TF-IDF | Multilingual E5 |
|---|---:|---:|
| Precision@3 | 0.3333 | 0.3333 |
| Recall@3 | 1.0000 | 1.0000 |
| MRR | 0.8000 | 0.9000 |
| Average Latency (ms) | 1.11 | 18.13 |
| Setup Time (ms) | 8.33 | 9329.95 |

## 3. Analisis Per Query

| Query | TF-IDF Rank | E5 Rank |
|---|---:|---:|
| Q001 | 1 | 1 |
| Q002 | 2 | 1 |
| Q003 | 1 | 1 |
| Q004 | 2 | 1 |
| Q005 | 1 | 1 |
| Q006 | 2 | 2 |
| Q007 | 1 | 2 |
| Q008 | 1 | 1 |
| Q009 | 1 | 1 |
| Q010 | 2 | 1 |

## 4. Pembahasan

TF-IDF memiliki latency pencarian lebih rendah dibandingkan
Multilingual E5. Metode ini ringan karena menggunakan representasi
berbasis frekuensi kata tanpa memuat model embedding.

Multilingual E5 menghasilkan MRR lebih tinggi, yaitu 0.90,
dibandingkan TF-IDF sebesar 0.80. Hal ini menunjukkan bahwa E5
lebih baik dalam menempatkan dokumen relevan pada posisi teratas
berdasarkan dataset pengujian ini.

Walaupun demikian, E5 masih mengalami kesalahan pengurutan pada
Q006 dan Q007. Pada Q007, dokumen perubahan data mahasiswa
berada di posisi pertama, sementara dokumen perpustakaan berada
di posisi kedua.

## 5. Keterbatasan

1. Dataset hanya terdiri dari 12 dokumen sintetis.
2. Pengujian hanya menggunakan 10 query.
3. Ground truth ditentukan secara manual oleh pembuat dataset.
4. Belum dilakukan penilaian relevansi oleh pengguna atau pakar akademik.
5. Hasil latency dipengaruhi oleh perangkat keras dan lingkungan pengujian.
6. Hasil eksperimen tidak dapat dianggap sebagai representasi performa
   sistem administrasi akademik universitas secara nyata.

## 6. Kesimpulan

Pada eksperimen ini, Multilingual E5 menghasilkan MRR lebih tinggi
daripada TF-IDF, sedangkan TF-IDF memiliki waktu pencarian dan
waktu persiapan yang lebih rendah.

Dengan demikian, semantic search berbasis embedding menunjukkan
potensi untuk meningkatkan kualitas pengurutan hasil pencarian
dokumen, tetapi memiliki biaya komputasi lebih tinggi.

Pengujian lanjutan dengan dataset yang lebih besar dan ground truth
yang divalidasi manusia diperlukan sebelum penerapan produksi.
