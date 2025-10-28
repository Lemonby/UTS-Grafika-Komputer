import streamlit as st
import cv2 as cv
import os

# Konfigurasi halaman
st.set_page_config(page_title="My Dashboard", layout="wide")

# Judul halaman
st.title("Judul Website Menggunakan Framework Streamlit")

# Path gambar
img_path = "source-img/zenitsu-agatsuma.png"

# Cek apakah file ada
if os.path.exists(img_path):
    # Baca gambar
    img = cv.imread(img_path)

    # Pastikan gambar berhasil dibaca
    if img is not None:
        st.image(img, channels="BGR", caption="Zenitsu Agatsuma")
    else:
        st.error("Gagal membaca gambar. Format file mungkin tidak valid.")
else:
    st.error(f"File ga ditemukan di path: {img_path}")
    st.info("💡 Pastikan path gambar benar relatif terhadap file main.py kamu.")


# with st.sidebar:
#     st.info("gambar dari muhamad agung")

st.title("judul website punya gw")

img = cv.imread("source-img/zenitsu-agatsuma.png")

col1, col2 = st.columns([0.5,0.5])

with col1:
    st.image(img, channels="BGR", use_container_width = True)
with col2:
    st.image(img, channels="BGR", use_container_width = True)