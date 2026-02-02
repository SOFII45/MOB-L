import streamlit as st
import sqlite3

st.markdown("<style>[data-testid='stAppViewContainer'] { background-color: #0F172A; }</style>", unsafe_allow_html=True)

st.title("🔑 Giriş")
with st.form("login"):
    mail = st.text_input("E-Posta")
    sifre = st.text_input("Şifre", type="password")
    if st.form_submit_button("GİRİŞ YAP"):
        if mail == "admin" and sifre == "1234": # Burayı DB'ye bağlayabilirsin
            st.session_state.giris_basarili = True
            st.session_state.kullanici_rol = "Başkan"
            st.session_state.kullanici_ad = "Başkan"
            st.success("Giriş Başarılı!")
            st.switch_page("pages/panel.py")
        else:
            st.error("Hatalı Giriş!")