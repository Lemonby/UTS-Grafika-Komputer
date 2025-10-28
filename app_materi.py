import streamlit as st
import os
# from docx import Document

st.set_page_config(
    page_title="Rangkuman Grafika Komputer",
    page_icon="🖥️",
    layout="wide"
)

st.title("🤫 Rangkuman Mata Kuliah Grafika Komputer 🤫")
st.write("Selamat datang di web rangkuman materi Grafika Komputer! 💻")

st.sidebar.header("List Materi Grafika Komputer")
menu = st.sidebar.radio(
    "Pilih Pertemuan:",
    ["Beranda"] + [f"Pertemuan {i}" for i in range(1, 9)]
)

def read_docx(file_path):
    doc = Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs])

if menu == "Beranda":
    st.subheader("Tentang Website Ini")
    st.markdown("""
    Website ini isinya rangkuman dan praktikum/demo **Grafika Komputer** selama 8 pertemuan.

    - Materi teori yang upload pake `.docx` atau `.md`
    - Materi praktikum bisa pake `.py` (kode Python interaktif)
    - Tekan tombol **Run Kode** buat menjalankan contoh kodenya

    ---
    **Dibuat oleh:** Muhamad Agung Somomiharjo and genk  
    **Dosen pengampu:** _(Pak Arya Jaya)_
    """)
else:
    pertemuan_num = int(menu.split()[-1])
    # docx_file = f"materi/pertemuan{pertemuan_num}.docx"
    py_file = f"materi/pertemuan{pertemuan_num}.py"

    st.subheader(f"📖 {menu}")

    # === Jika pake file DOCX, tampilkan sebagai teks ===
    # if os.path.exists(docx_file):
    #     content = read_docx(docx_file)
    #     st.markdown(content)
    # else:
    #     st.info("Belum ada file .docx untuk materi ini.")

    # === Jika ada file PY, tampilkan kode dan tombol run ===
    if os.path.exists(py_file):
        st.markdown("---")
        st.write("### Kode Praktikum:")
        with open(py_file, "r", encoding="utf-8") as f:
            code = f.read()
        st.code(code, language="python")

        if st.button("▶️ Jalankan Kode", key=f"run_{pertemuan_num}"):
            st.write("**Output:**")
            try:
                # Filter: hapus baris yang memanggil set_page_config
                safe_code = "\n".join([
                    line for line in code.splitlines()
                    if "st.set_page_config" not in line
                ])

                exec_locals = {}
                exec(safe_code, {"st": st}, exec_locals)
            except Exception as e:
                st.error(f"Terjadi error saat menjalankan kode: {e}")

    else:
        st.info("Belom ada file .py untuk pertemuan ini.")

st.markdown("---")
st.markdown("<center>© 2025 Muhamad Agung S | Grafika Komputer</center>", unsafe_allow_html=True)