import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Olist E-Commerce Dashboard", page_icon="🛒", layout="wide")
sns.set_theme(style="whitegrid")


@st.cache_data
def load_data():
    main = pd.read_csv("dashboard_data/main_data.csv", parse_dates=["order_purchase_timestamp"])
    rfm = pd.read_csv("dashboard_data/rfm_data.csv")
    return main, rfm


main, rfm = load_data()
fmt_rp = lambda v: f"R$ {v:,.0f}".replace(",", ".")
fmt_n = lambda v: f"{v:,.0f}".replace(",", ".")

st.sidebar.header("Filter Data")
min_d, max_d = main["order_purchase_timestamp"].min().date(), main["order_purchase_timestamp"].max().date()
default_start = max(min_d, pd.Timestamp("2017-01-01").date())
date_range = st.sidebar.date_input("Periode pembelian", value=(default_start, max_d), min_value=min_d, max_value=max_d)
categories = sorted(main["category"].unique())
sel_cat = st.sidebar.multiselect("Kategori produk (kosong = semua)", categories)
states = sorted(main["customer_state"].dropna().unique())
sel_state = st.sidebar.multiselect("Negara bagian pelanggan (kosong = semua)", states)

if len(date_range) != 2:
    st.info("Pilih tanggal awal dan akhir pada filter periode.")
    st.stop()

mask = main["order_purchase_timestamp"].dt.date.between(date_range[0], date_range[1])
if sel_cat:
    mask &= main["category"].isin(sel_cat)
if sel_state:
    mask &= main["customer_state"].isin(sel_state)
items = main[mask]
if items.empty:
    st.warning("Tidak ada data untuk kombinasi filter ini.")
    st.stop()

orders = (items.groupby("order_id")
               .agg(month=("order_purchase_timestamp", lambda s: s.iloc[0].to_period("M").to_timestamp()),
                    revenue=("price", "sum"),
                    review_score=("review_score", "first"),
                    delay_days=("delay_days", "first"),
                    is_late=("is_late", "first"),
                    delivery_days=("delivery_days", "first"),
                    state=("customer_state", "first"))
               .reset_index())

st.title("🛒 Olist E-Commerce: From Data to Insight")
st.caption("Dashboard analisis pesanan e-commerce Brasil (pesanan berstatus delivered, 2016-2018). "
           "Pendapatan dihitung dari harga produk, tanpa ongkir.")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total pendapatan", fmt_rp(items["price"].sum()))
k2.metric("Jumlah pesanan", fmt_n(orders["order_id"].nunique()))
k3.metric("Rata-rata review", f"{orders['review_score'].mean():.2f} / 5")
k4.metric("Pesanan terlambat", f"{orders['is_late'].mean() * 100:.1f}%")

tab1, tab2, tab3 = st.tabs(["Penjualan", "Pengiriman & Kepuasan", "Segmentasi Pelanggan"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Kategori dengan pendapatan tertinggi")
        top = (items.groupby("category")["price"].sum().sort_values(ascending=False).head(10).reset_index())
        fig, ax = plt.subplots(figsize=(6, 4.5))
        sns.barplot(data=top, y="category", x="price", color="#4C78A8", ax=ax)
        ax.set_xlabel("Pendapatan (R$)"); ax.set_ylabel("")
        ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x/1e6:.1f} jt"))
        st.pyplot(fig)
    with c2:
        st.subheader("Tren bulanan")
        monthly = orders.groupby("month").agg(orders=("order_id", "nunique"), revenue=("revenue", "sum"))
        fig, ax1 = plt.subplots(figsize=(6, 4.5))
        ax1.bar(monthly.index, monthly["orders"], width=20, color="#BFD7EA")
        ax1.set_ylabel("Jumlah pesanan")
        ax2 = ax1.twinx()
        ax2.plot(monthly.index, monthly["revenue"], color="#E4572E", marker="o")
        ax2.set_ylabel("Pendapatan (R$)"); ax2.grid(False)
        ax2.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x/1e6:.1f} jt"))
        fig.autofmt_xdate()
        st.pyplot(fig)
    st.info("**Insight:** 10 kategori teratas menyumbang sekitar 62% pendapatan (data lengkap), dipimpin "
            "`health_beauty`, `watches_gifts`, dan `bed_bath_table`. Pesanan tumbuh pesat sepanjang 2017, "
            "memuncak di November 2017, lalu stabil di 2018.")

with tab2:
    rated = orders.dropna(subset=["review_score"]).copy()
    bins = [-np.inf, 0, 3, 7, 14, np.inf]
    labels = ["Tepat waktu / lebih awal", "Telat 1-3 hari", "Telat 4-7 hari", "Telat 8-14 hari", "Telat >14 hari"]
    rated["bucket"] = pd.cut(rated["delay_days"], bins=bins, labels=labels)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Review vs keterlambatan")
        b = rated.groupby("bucket", observed=True)["review_score"].agg(["mean", "count"]).reset_index()
        fig, ax = plt.subplots(figsize=(6, 4.5))
        sns.barplot(data=b, x="bucket", y="mean", hue="bucket", dodge=False, legend=False,
                    palette=["#4C9F70", "#F2A65A", "#E4572E", "#C0392B", "#8E1B10"][:len(b)], ax=ax)
        for i, r in b.iterrows():
            ax.text(i, r["mean"] + 0.05, f"{r['mean']:.2f}", ha="center", fontsize=9)
        ax.set_ylim(0, 5.2); ax.set_xlabel(""); ax.set_ylabel("Rata-rata review (1-5)")
        plt.xticks(rotation=20, ha="right")
        st.pyplot(fig)
    with c2:
        st.subheader("Sebaran skor: tepat waktu vs terlambat")
        dist = (pd.crosstab(rated["is_late"].map({False: "Tepat waktu", True: "Terlambat"}),
                            rated["review_score"], normalize="index") * 100)
        fig, ax = plt.subplots(figsize=(6, 4.5))
        dist.plot(kind="barh", stacked=True, ax=ax,
                  color=["#C0392B", "#E4572E", "#F2C94C", "#8CC084", "#2E8B57"])
        ax.set_xlabel("Persentase pesanan (%)"); ax.set_ylabel("")
        ax.legend(title="Skor", bbox_to_anchor=(1.01, 1), loc="upper left")
        st.pyplot(fig)
    st.subheader("Waktu kirim dan keterlambatan per negara bagian (10 terbanyak)")
    st_tbl = (orders.groupby("state")
                    .agg(pesanan=("order_id", "nunique"),
                         rata2_hari_kirim=("delivery_days", "mean"),
                         terlambat_persen=("is_late", lambda s: s.mean() * 100))
                    .sort_values("pesanan", ascending=False).head(10).round(1))
    st.dataframe(st_tbl, width="stretch")
    st.info("**Insight:** pesanan terlambat mendapat rata-rata review jauh lebih rendah (sekitar 2,3 vs 4,3). "
            "Penurunan terbesar terjadi saat keterlambatan lebih dari 3 hari.")

with tab3:
    st.caption("Segmentasi memakai seluruh data pelanggan (tidak terpengaruh filter): RFM + K-Means (K=4).")
    seg = (rfm.groupby("segment")
              .agg(pelanggan=("customer_unique_id", "size"), monetary=("monetary", "sum"),
                   recency=("recency", "mean"), frequency=("frequency", "mean"),
                   avg_monetary=("monetary", "mean")))
    seg["% pelanggan"] = seg["pelanggan"] / seg["pelanggan"].sum() * 100
    seg["% pendapatan"] = seg["monetary"] / seg["monetary"].sum() * 100
    seg = seg.sort_values("pelanggan", ascending=False)
    c1, c2 = st.columns([3, 2])
    with c1:
        fig, ax = plt.subplots(figsize=(7, 4.5))
        x = np.arange(len(seg)); w = 0.38
        ax.bar(x - w/2, seg["% pelanggan"], w, label="% pelanggan", color="#BFD7EA")
        ax.bar(x + w/2, seg["% pendapatan"], w, label="% pendapatan", color="#E4572E")
        ax.set_xticks(x); ax.set_xticklabels(seg.index, rotation=15, ha="right")
        ax.set_ylabel("Persentase (%)"); ax.legend()
        st.pyplot(fig)
    with c2:
        show = seg[["pelanggan", "recency", "frequency", "avg_monetary"]].round(1)
        show.columns = ["Pelanggan", "Recency (hari)", "Frequency", "Rata2 belanja (R$)"]
        st.dataframe(show, width="stretch")
    st.info("**Insight:** hanya sekitar 3% pelanggan yang membeli lebih dari sekali. Segmen *Big Spender* "
            "(sekitar 40% pelanggan) menyumbang sekitar 68% pendapatan, sehingga program retensi paling efektif "
            "menyasar pelanggan baru dan big spender.")
