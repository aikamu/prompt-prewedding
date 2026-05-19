import streamlit as st

# Konfigurasi halaman agar rapi saat di-embed
st.set_page_config(page_title="AIKamu Generator", layout="centered")

# Menggunakan CSS kustom agar font mirip dengan website kamu
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@400;600&display=swap');
    h1 { font-family: 'Playfair Display', serif; color: #1a1a1a; text-align: center; }
    p, label { font-family: 'Inter', sans-serif; }
    </style>
""", unsafe_allow_html=True)

st.title("AIKamu Reference Generator")
st.write("Unggah foto referensi kamu untuk membuat prompt kustom secara instan.")

# 1. Fitur Upload Gambar
uploaded_file = st.file_uploader("1. Pilih Foto Referensi Baju / Pose", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Menampilkan preview gambar yang di-upload
    st.image(uploaded_file, caption="Gambar Referensi Berhasil Dimuat", use_container_width=True)
    
    # 2. Kolom Input Pengunjung
    detail_baju = st.text_input("2. Deskripsikan Baju/Pose di Foto (Bahasa Inggris agar AI akurat):", 
                                value="traditional royal wedding dress with gold accents")
    
    gaya_foto = st.selectbox("3. Pilih Gaya Foto AI:", [
        "Hyper-realistic editorial photography, high fashion studio lighting",
        "Cinematic outdoor lighting, epic fantasy atmospheric, golden hour misty background"
    ])
    
    # 3. Rumus Penggabungan Prompt
    prompt_final = f"{gaya_foto}, a beautiful Indonesian couple inspired by the uploaded reference image, wearing {detail_baju}, highly detailed faces, intricate embroidery, 8k resolution, shot on Hasselblad --ar 4:5"
    
    # Menampilkan Hasil Prompt
    st.subheader("Hasil Prompt Racikan:")
    st.code(prompt_final, language="text")
    
    st.success("Salin teks di atas dan tempel di Midjourney atau Bing Image Creator!")
else:
    st.info("Silakan unggah foto di atas terlebih dahulu untuk memunculkan racikan prompt.")
