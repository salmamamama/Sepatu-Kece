import streamlit as st
import pandas as pd

# Set konfigurasi halaman
st.set_page_config(page_title="Website Sepatu", layout="wide")

st.title("👟 Katalog Toko Sepatu")
st.write("Selamat datang di koleksi sepatu terbaik kami!")
st.divider()

# Membaca data dari CSV
try:
    df = pd.read_csv('data_sepatu1.csv')
    
    # Membuat grid/kolom untuk tampilan sepatu
    cols = st.columns(3)

    for index, row in df.iterrows():
        # Menentukan kolom mana sepatu akan ditampilkan
        with cols[index % 3]:
            # Menampilkan gambar sepatu
            try:
                st.image(row['foto'], use_container_width=True)
            except:
                st.warning(f"Gambar {row['foto']} tidak ditemukan")
            
            # Menampilkan informasi detail
            st.subheader(row['nama'])
            st.caption(f"Kategori: {row['kategori']}")
            
            # Format harga ke Rupiah
            harga_formatted = f"Rp {row['harga']:,}".replace(',', '.')
            st.markdown(f"**Harga:** {harga_formatted}")
            
            st.write(f"Stok: {row['stok']}")
            
            # Tombol Status
            if row['status'].lower() == 'tersedia':
                st.success("Tersedia")
            else:
                st.error("Habis")
            
            st.button("Beli Sekarang", key=f"btn_{index}")
            st.divider()

except FileNotFoundError:
    st.error("File 'data_sepatu1.csv' tidak ditemukan. Pastikan file berada di folder yang sama.")