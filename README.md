# Olist E-Commerce: From Data to Insight

Analisis data end-to-end (data wrangling, EDA, visualisasi, dan segmentasi pelanggan RFM + K-Means) pada **E-Commerce Public Dataset (Olist)**, lengkap dengan dashboard interaktif Streamlit. Dibuat untuk Machine Learning Assignment *From Data to Insight: Exploratory Data Analysis for Decision Making*.

- **Nama:** Agna Fadilla
- **Dashboard (Streamlit):** https://olist-ecommerce-eda-gt76bhfjpxlu9atzmkdabe.streamlit.app/

## Dataset

[E-Commerce Public Dataset (Olist)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce): data pesanan e-commerce Brasil tahun 2016 hingga 2018. Folder `data/` berisi 8 tabel yang dipakai (tabel `geolocation` tidak disertakan karena tidak dibutuhkan dan berukuran besar):

`customers`, `orders`, `order_items`, `order_payments`, `order_reviews`, `products`, `sellers`, `product_category_name_translation`.

## Pertanyaan Bisnis

1. Kategori produk apa yang menyumbang pendapatan terbesar, dan bagaimana tren pendapatan serta jumlah pesanan per bulan?
2. Apakah keterlambatan pengiriman memengaruhi kepuasan pelanggan (review score), dan seberapa besar pengaruhnya?

Analisis lanjutan (opsional): segmentasi pelanggan dengan RFM dan K-Means sebagai pendukung insight.

## Struktur Repository

```
.
├── notebook.ipynb         # analisis lengkap (wrangling, EDA, visualisasi, RFM + K-Means)
├── dashboard.py           # aplikasi Streamlit
├── requirements.txt
├── data/                  # dataset mentah (CSV)
├── dashboard_data/        # data bersih hasil notebook, dipakai dashboard
└── images/                # grafik hasil notebook
```

## Cara Menjalankan

```bash
# 1. (opsional) buat virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. install dependensi
pip install -r requirements.txt

# 3. jalankan notebook (hasilnya juga membuat ulang folder dashboard_data/)
jupyter notebook notebook.ipynb

# 4. jalankan dashboard
streamlit run dashboard.py
```

Folder `dashboard_data/` sudah disertakan, jadi dashboard bisa langsung dijalankan tanpa menjalankan notebook terlebih dahulu.

## Ringkasan Insight

- **Kategori dan tren:** 10 dari 74 kategori menyumbang sekitar 62% pendapatan; `health_beauty` (9,3%), `watches_gifts` (8,8%), dan `bed_bath_table` (7,7%) memimpin. Pesanan naik dari 750 (Jan 2017) menjadi 7.069 (Jan 2018), memuncak di November 2017, lalu stabil di 2018.
- **Keterlambatan dan kepuasan:** rata-rata review pesanan tepat waktu 4,29 vs 2,27 untuk pesanan terlambat. Pesanan terlambat hanya 6,8% dari total, tetapi menyumbang sekitar 32% dari semua review bernilai 1 atau 2. Penurunan terbesar terjadi saat keterlambatan lebih dari 3 hari.
- **Segmentasi pelanggan:** hanya 3% pelanggan yang membeli lebih dari sekali. Segmen *Big Spender* (40,5% pelanggan) menyumbang 67,8% pendapatan, sehingga program retensi paling efektif menyasar pelanggan baru dan big spender.
- **Catatan:** hasil menunjukkan hubungan (korelasi), bukan sebab-akibat; pendapatan dihitung dari harga produk tanpa ongkir.

## Tangkapan Layar Dashboard

<!-- Tambahkan screenshot dashboard di sini, misalnya: ![Dashboard](images/dashboard.png) -->
