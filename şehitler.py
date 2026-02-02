import streamlit as st
import sqlite3

# Sayfa Ayarları (Mobil Uyumlu)
st.set_page_config(page_title="Şehitler Köşesi", layout="centered")

# Şehitler Köşesi Özel CSS
st.markdown("""
    <style>
    /* Derin ve saygın bir arka plan */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #0f172a 0%, #000000 100%);
        color: white;
    }
    
    .monument-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(212, 175, 55, 0.3); /* Hafif Altın Rengi */
        border-radius: 25px;
        padding: 20px;
        margin-bottom: 30px;
        text-align: center;
        backdrop-filter: blur(10px);
    }
    
    .sehit-img {
        width: 150px;
        height: 150px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #D4AF37; /* Altın Çerçeve */
        margin-bottom: 15px;
        box-shadow: 0 0 20px rgba(212, 175, 55, 0.2);
    }
    
    .sehit-name {
        font-size: 22px;
        font-weight: bold;
        color: #D4AF37;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    
    .sehit-info {
        font-size: 14px;
        color: #e2e8f0;
        line-height: 1.6;
        font-style: italic;
        margin-top: 10px;
    }
    
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #D4AF37, transparent);
        margin: 15px 0;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: white;'>🎖️ ŞEHİTLER KÖŞESİ</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #D4AF37; font-size: 14px;'>Ruhları Şad, Mekanları Cennet Olsun.</p>", unsafe_allow_html=True)
st.write("---")

# Veritabanından Şehitleri Çek
conn = sqlite3.connect('dernek_merkez.db')
c = conn.cursor()
c.execute("SELECT ad, bilgi, resim FROM sehitler")
sehitler = c.fetchall()
conn.close()

if sehitler:
    for ad, bilgi, resim in sehitler:
        # Mobil Anıt Kartı
        st.markdown(f"""
            <div class="monument-card">
                <img src="{resim if resim else 'https://via.placeholder.com/150'}" class="sehit-img">
                <div class="sehit-name">{ad}</div>
                <div class="divider"></div>
                <div class="sehit-info">"{bilgi}"</div>
            </div>
        """, unsafe_allow_html=True)
else:
    st.info("Kayıtlı bilgi bulunmamaktadır.")

# Alt boşluk
st.write("<br><br><br>", unsafe_allow_html=True)