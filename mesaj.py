import streamlit as st
import sqlite3
import os
from datetime import datetime

# Kırmızı CSS
if os.path.exists("style.css"):
    with open("style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if 'giris_basarili' not in st.session_state or not st.session_state.giris_basarili:
    st.warning("Lütfen önce ana sayfadan giriş yapınız!")
    st.stop()

st.title("💬 Mesaj Panosu")
# ... geri kalan kodlar sola yaslı ve düzenli olmalı

st.title("💬 Mesaj Panosu")
conn = sqlite3.connect('dernek_merkez.db')
c = conn.cursor()

with st.form("mesaj_yaz"):
    txt = st.text_area("Mesajınızı Buraya Yazın")
    if st.form_submit_button("Gönder"):
        c.execute("INSERT INTO mesajlar (isim, mesaj, tarih) VALUES (?,?,?)", 
                  (st.session_state.get('kullanici_ad', 'Anonim'), txt, datetime.now().strftime("%d.%m.%Y %H:%M")))
        conn.commit()
        st.rerun()

c.execute("SELECT * FROM mesajlar ORDER BY id DESC")
for m in c.fetchall():
    st.info(f"👤 **{m[1]}**: {m[2]} \n\n 🕒 {m[3]}")
conn.close()