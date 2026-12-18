# Olist E-Commerce: From Data to Insight

Proyek ini adalah model Machine Learning untuk menganalisis data pesanan e-commerce Olist dari awal sampai akhir. Saya membersihkan data, mengeksplorasinya, membuat visualisasi, lalu menampilkan hasilnya di dashboard Streamlit. Saya juga mencoba mengelompokkan pelanggan dengan RFM dan K-Means untuk memperkuat insight yang didapat.

- Nama: Agna Fadilla
- Dashboard: https://olist-ecommerce-eda-gt76bhfjpxlu9atzmkdabe.streamlit.app/

## Dataset

Dataset yang dipakai adalah [E-Commerce Public Dataset (Olist)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), yaitu data pesanan e-commerce di Brasil tahun 2016 sampai 2018. Folder `data/` berisi 8 tabel: `customers`, `orders`, `order_items`, `order_payments`, `order_reviews`, `products`, `sellers`, dan `product_category_name_translation`. Tabel `geolocation` tidak saya sertakan karena tidak dipakai dan ukurannya besar.

## Pertanyaan yang Dijawab

1. Kategori produk apa yang menyumbang pendapatan terbesar, dan bagaimana tren pendapatan serta jumlah pesanan per bulan?
2. Apakah keterlambatan pengiriman memengaruhi review score pelanggan, dan seberapa besar pengaruhnya?

## Isi Repository

```
.
├── notebook.ipynb         # analisis lengkap dari wrangling sampai RFM + K-Means
├── dashboard.py           # aplikasi Streamlit
├── requirements.txt
├── data/                  # dataset mentah (CSV)
├── dashboard_data/        # data hasil pembersihan untuk dashboard
└── images/                # grafik dari notebook
```

## Cara Menjalankan

```
pip install -r requirements.txt
jupyter notebook notebook.ipynb
streamlit run dashboard.py
```

Dashboard bisa langsung dijalankan karena data yang sudah dibersihkan tersedia di folder `dashboard_data/`. Notebook hanya perlu dijalankan kalau ingin melihat proses analisisnya atau membuat ulang data tersebut.

## Ringkasan Insight

- Sepuluh dari 74 kategori menyumbang sekitar 62% pendapatan. Tiga teratas adalah `health_beauty` (9,3%), `watches_gifts` (8,8%), dan `bed_bath_table` (7,7%). Jumlah pesanan naik dari 750 pada Januari 2017 menjadi 7.069 pada Januari 2018, memuncak di November 2017, lalu stabil sepanjang 2018.
- Rata-rata review pesanan tepat waktu adalah 4,29, sedangkan pesanan terlambat hanya 2,27. Pesanan terlambat cuma 6,8% dari total, tetapi menyumbang sekitar 32% dari semua review bernilai 1 atau 2. Penurunan terbesar terjadi ketika keterlambatan lebih dari 3 hari.
- Hanya 3% pelanggan yang pernah membeli lebih dari sekali. Kelompok Big Spender (40,5% pelanggan) menyumbang 67,8% pendapatan, jadi program retensi paling cocok menyasar pelanggan baru dan kelompok ini.
- Semua temuan ini menunjukkan hubungan antar data, bukan sebab-akibat. Pendapatan dihitung dari harga produk tanpa ongkir.

## Tampilan Dashboard

![Dashboard](images/dashboard.png)
