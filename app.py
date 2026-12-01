from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan kantin")

# Membaca dataset dan hitung omset penjualan
data = pd.read_csv(
    Path(__file__).with_name ("penjualan_kantin.csv"),
        parse_dates=["tanggal"]
)

data["omset"] = data["harga_satuan"] * data["jumlah"]

# Filter di sidebar
periode = st.sidebar.date_input(
    "Pilih Periode Tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("Silakan pilih periode tanggal yang valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("Tidak ada data penjualan pada periode ini.")
    st.stop()

# Dua metric utama: Omset dan Jumlah Penjualan
kolom1, kolom2 = st.columns(2)
omset = f"Rp {data['omset'].sum():,.0f}".replace(",", ".")

kolom1.metric("Omset Penjualan", omset)
kolom2.metric("Jumlah Penjualan", f"{data['jumlah'].sum()} unit")

# Grafik dan tabel penjualan
st.subheader("Omset Penjualan per Hari")
st.line_chart(data.groupby("tanggal")["omset"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)