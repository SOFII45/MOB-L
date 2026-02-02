import streamlit as st
import os

# Sayfa Ayarları
st.set_page_config(page_title="Hakkımızda | Ülkü Ocakları", layout="wide")

# CSS Yükle (Kurumsal Tasarım)
if os.path.exists("style.css"):
    with open("style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# GİRİŞ KONTROLÜ
if 'giris_basarili' not in st.session_state or not st.session_state.giris_basarili:
    st.warning("Lütfen önce ana sayfadan giriş yapınız!")
    st.stop()

# Üst Bilgi / Hero Bölümü
st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #003366; border-radius: 10px; margin-bottom: 30px;'>
        <h1 style='color: white !important; margin: 0;'>ÜLKÜ OCAKLARI EĞİTİM VE KÜLTÜR VAKFI</h1>
        <p style='color: #ddd;'>Türk Gençliğinin Yol Başçısı</p>
    </div>
""", unsafe_allow_html=True)

# İki Sütunlu Yapı (Genel Başkan ve Tarihçe)
col1, col2 = st.columns([1, 2])

with col1:
    # Sitedeki Genel Başkan görsellerine atıf
    st.image("https://ulkuocaklari.org.tr/frontend/images/genel_baskan.jpg", caption="Ahmet Yiğit Yıldırım - Genel Başkan")
    st.markdown("""
        <div style='border: 1px solid #003366; padding: 15px; border-radius: 5px; background-color: white;'>
            <h4 style='color: #003366; text-align: center;'>Genel Başkanımız</h4>
            <p style='font-size: 14px; text-align: justify;'>
                "Ülkü Ocakları, Türk Milleti'nin geleceğini inşa edecek olan gençliğin yetiştiği en kutsal çatıdır."
            </p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("📜 Tarihçemiz")
    st.info("""
        Ülkü Ocakları Eğitim ve Kültür Vakfı, Türk Milleti’nin varlık davasına inanmış, 
        milli ve manevi değerleri rehber edinmiş bir gençlik hareketidir. 1960'lı yıllardan 
        günümüze kadar, Türk gençliğinin akademik, kültürel ve ahlaki gelişimine öncülük etmiştir.
    """)
    
    tab1, tab2 = st.tabs(["🎯 Vizyonumuz", "🚀 Misyonumuz"])
    
    with tab1:
        st.markdown("""
        - Türk Dünyası'nın birliğini hedefleyen bir nesil yetiştirmek.
        - Bilimde, sanatta ve teknolojide dünyayla yarışan lider Türkiye ideali.
        - Milli kimliğini koruyan, evrensel değerlere hakim gençlik.
        """)
        
    with tab2:
        st.markdown("""
        - Türk gençliğini her türlü zararlı alışkanlıktan korumak.
        - Eğitim faaliyetleri ile gençlerin akademik başarısını desteklemek.
        - Kültürel etkinlikler ile milli şuuru diri tutmak.
        """)

# Alt Bölüm - Kurumsal Slogan
st.write("---")
st.markdown("<h3 style='text-align: center; color: #cc0000;'>Daima İleri, Hep İleri!</h3>", unsafe_allow_html=True)