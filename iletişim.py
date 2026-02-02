import streamlit as st
import sqlite3
from datetime import datetime

st.set_page_config(page_title="Kurumsal & İletişim", layout="centered")

# Mobil Kurumsal Tasarım CSS
st.markdown("""
    <style>
    .about-box {
        background: white;
        border-radius: 20px;
        padding: 20px;
        border-left: 8px solid #1E3A8A;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        margin-bottom: 25px;
    }
    .contact-card {
        background: #1E3A8A;
        color: white;
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 25px;
    }
    .message-form {
        background: #fdfdfd;
        border-radius: 20px;
        padding: 20px;
        border: 1px solid #E5E7EB;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 12px !important;
    }
    </style>
""", unsafe_allow_html=True)

# 1. HAKKIMIZDA BÖLÜMÜ
st.markdown("<h2 style='text-align: center; color: #1E3A8A;'>🏛️ Hakkımızda</h2>", unsafe_allow_html=True)
st.markdown("""
    <div class="about-box">
        <p style='color: #374151; line-height: 1.6;'>
            Ülkü Ocakları, Türk milletinin geleceği olan gençleri; milli, manevi ve kültürel değerlerle donatmayı hedefleyen, 
            eğitim ve kültür odaklı bir vakıftır. "Eğitimde öncü, kültürde köprü" vizyonuyla çalışmalarımıza devam ediyoruz.
        </p>
    </div>
""", unsafe_allow_html=True)

# 2. İLETİŞİM KARTI
st.markdown("""
    <div class="contact-card">
        <h4 style='margin-bottom:10px;'>📍 İletişim Bilgileri</h4>
        <p style='font-size:14px; margin:0;'>🏠 Ankara/Balgat Genel Merkez</p>
        <p style='font-size:14px; margin:0;'>📞 0312 XXX XX XX</p>
        <p style='font-size:14px; margin:0;'>✉️ kurumsal@ulkuocaklari.org.tr</p>
    </div>
""", unsafe_allow_html=True)

# 3. MESAJ BÖLÜMÜ (BİZE YAZIN)
st.markdown("<h3 style='color: #1E3A8A;'>💬 Bize Mesaj Gönder</h3>", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="message-form">', unsafe_allow_html=True)
    
    with st.form("mesaj_formu", clear_on_submit=True):
        ad_soyad = st.text_input("Adınız Soyadınız")
        konu = st.selectbox("Konu", ["Genel", "Eğitim", "Bağış", "Üyelik", "Diğer"])
        mesaj = st.text_area("Mesajınız", placeholder="Size nasıl yardımcı olabiliriz?")
        
        submit = st.form_submit_button("Mesajı Gönder")
        
        if submit:
            if ad_soyad and mesaj:
                tarih = datetime.now().strftime("%d/%m/%Y %H:%M")
                conn = sqlite3.connect('dernek_merkez.db')
                c = conn.cursor()
                # Not: Veritabanında 'mesajlar' tablosunun olduğunu varsayıyoruz
                c.execute("INSERT INTO mesajlar (ad, konu, icerik, tarih) VALUES (?, ?, ?, ?)", 
                          (ad_soyad, konu, mesaj, tarih))
                conn.commit()
                conn.close()
                st.success("✅ Mesajınız başarıyla iletildi. En kısa sürede döneceğiz.")
            else:
                st.warning("⚠️ Lütfen boş alan bırakmayın.")
                
    st.markdown('</div>', unsafe_allow_html=True)

# Alt boşluk
st.write("<br><br><br>", unsafe_allow_html=True)