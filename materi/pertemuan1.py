import streamlit as st
import pandas as pd
import numpy as np

st.title("Dashboard Penjualan 📊")

# Input
tahun = st.selectbox("Pilih tahun:", [2022, 2023, 2024])
st.write(f"Data tahun {tahun}")

# Data dummy
data = pd.DataFrame({
    "Bulan": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun"],
    "Penjualan": np.random.randint(1000, 5000, 6)
})

# Tabel
st.dataframe(data)

# Grafik
st.line_chart(data.set_index("Bulan"))

# Download data
st.download_button(
    label="Download CSV",
    data=data.to_csv(index=False),
    file_name=f"penjualan_{tahun}.csv",
    mime="text/csv"
)
st.success("Data berhasil dimuat!")