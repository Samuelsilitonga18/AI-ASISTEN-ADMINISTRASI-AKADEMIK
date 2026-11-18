# TP6 - Embedding & Semantic Search

## 1. Tujuan

Mengevaluasi penggunaan embedding multilingual untuk pencarian dokumen administrasi akademik menggunakan pendekatan semantic search.

Eksperimen membandingkan TF-IDF sebagai baseline dengan multilingual sentence embedding.

## 2. Metode

### Baseline: TF-IDF

Menggunakan representasi TF-IDF dan cosine similarity untuk mengurutkan dokumen berdasarkan kemiripan kata.

### Semantic Search: Multilingual E5

Menggunakan model `intfloat/multilingual-e5-small` untuk menghasilkan embedding dokumen dan query.

Prefix yang digunakan:
- Dokumen: `passage:`
- Query: `query:`

Embedding dinormalisasi sebelum perhitungan cosine similarity.

## 3. Dataset

Dataset sintetis terdiri dari:
- 12 dokumen administrasi akademik.
- 10 query pengujian.
- Ground truth relevansi dokumen untuk setiap query.

Dataset bukan dokumen kebijakan resmi universitas.

## 4. Metrik Evaluasi

- Precision@3
- Recall@3
- Mean Reciprocal Rank (MRR)
- Average query latency
- Setup time

Setiap query diuji sebanyak lima kali setelah satu warm-up query.

## 5. Instalasi

Pastikan Python 3.11 tersedia.

Buat virtual environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instal dependensi:

```powershell
python -m pip install -r .\experiments\tp6-semantic-search\requirements.txt
```

## 6. Menjalankan Eksperimen

Dari root repository:

```powershell
python .\experiments\tp6-semantic-search\src\run_experiment.py
```

Model multilingual E5 akan diunduh ketika pertama kali digunakan.

## 7. Hasil

Hasil eksperimen tersimpan di:
- `results/summary.json`
- `results/per_query_results.csv`
- `results/analysis.md`

## 8. Keterbatasan

Dataset masih berskala kecil dan bersifat sintetis. Ground truth ditentukan secara manual. Hasil belum mewakili performa sistem administrasi akademik pada lingkungan produksi.

## 9. Teknologi

- Python 3.11
- NumPy
- Scikit-learn
- Sentence Transformers
- `intfloat/multilingual-e5-small`
