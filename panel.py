import streamlit as st
import sqlite3
import pandas as pd

# 1. GÜVENLİK VE SAYFA AYARI
st.set_page_config(page_title="Yönetim Paneli", layout="wide")

if 'giris_basarili' not in st.session_state or st.session_state.kullanici_rol != "Başkan":
    st.error("⚠️ Bu alana erişim yetkiniz yok!")
    st.stop()

# 2. PANEL ÖZEL CSS
st.markdown("""
    <style>
    .stat-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        text-align: center;
        border-bottom: 4px solid #1E3A8A;
    }
    .stat-val { font-size: 24px; font-weight: bold; color: #1E3A8A; }
    .stat-label { font-size: 14px; color: #6B7280; }
    </style>
""", unsafe_allow_html=True)

# 3. ÜST BİLGİ VE ÖZET İSTATİSTİKLER
st.title(f"🛡️ Hoş Geldin, {st.session_state.kullanici_ad}")
st.write("Sistemi buradan yönetebilirsin.")

# Veri tabanından sayıları çekelim (Özet için)
conn = sqlite3.connect('dernek_merkez.db')
h_sayisi = conn.execute("SELECT count(*) FROM haberler").fetchone()[0]
m_sayisi = conn.execute("SELECT count(*) FROM mesajlar").fetchone()[0]
s_sayisi = conn.execute("SELECT count(*) FROM sehitler").fetchone()[0]

c1, c2, c3 = st.columns(3)
with c1: st.markdown(f'<div class="stat-card"><div class="stat-val">{h_sayisi}</div><div class="stat-label">Haberler</div></div>', unsafe_allow_html=True)
with c2: st.markdown(f'<div class="stat-card"><div class="stat-val">{m_sayisi}</div><div class="stat-label">Gelen Mesajlar</div></div>', unsafe_allow_html=True)
with c3: st.markdown(f'<div class="stat-card"><div class="stat-val">{s_sayisi}</div><div class="stat-label">Şehit Kaydı</div></div>', unsafe_allow_html=True)

st.write("---")

# 4. YÖNETİM SEKMELERİ
tab1, tab2, tab3, tab4 = st.tabs(["📩 Gelen Mesajlar", "📢 Haber Ekle", "🎖️ Şehit Ekle", "🚀 Proje Yönetimi"])

with tab1:
    st.subheader("Gelen Son Mesajlar")
    mesajlar = pd.read_sql_query("SELECT * FROM mesajlar ORDER BY id DESC", conn)
    if not mesajlar.empty:
        st.dataframe(mesajlar, use_container_width=True)
        if st.button("Mesajları Temizle (Hepsini Sil)"):
            conn.execute("DELETE FROM mesajlar")
            conn.commit()
            st.rerun()
    else:
        st.info("Henüz mesaj yok.")

with tab2:
    st.subheader("Yeni Haber Yayınla")
    with st.form("haber_form"):
        h_baslik = st.text_input("Haber Başlığı")
        h_icerik = st.text_area("Haber İçeriği")
        h_tarih = st.date_input("Tarih")
        if st.form_submit_button("Yayınla"):
            conn.execute("INSERT INTO haberler (baslik, icerik, tarih) VALUES (?,?,?)", (h_baslik, h_icerik, str(h_tarih)))
            conn.commit()
            st.success("Haber başarıyla eklendi!")

with tab3:
    st.subheader("Şehit Kaydı Ekle")
    with st.form("sehit_form"):
        s_ad = st.text_input("Ad Soyad")
        s_bilgi = st.text_area("Kısa Bilgi/Biyografi")
        s_resim = st.text_input("Resim URL (Şimdilik Link)")
        if st.form_submit_button("Kaydet"):
            conn.execute("INSERT INTO sehitler (ad, bilgi, resim) VALUES (?,?,?)", (s_ad, s_bilgi, s_resim))
            conn.commit()
            st.success("Şehit kaydı eklendi.")

with tab4:
    st.subheader("Proje Ekle")
    with st.form("proje_form"):
        p_baslik = st.text_input("Proje Adı")
        p_icerik = st.text_area("Açıklama")
        p_resim = st.text_input("Kapak Resmi URL")
        if st.form_submit_button("Projeyi Başlat"):
            conn.execute("INSERT INTO projeler (baslik, icerik, resim) VALUES (?,?,?)", (p_baslik, p_icerik, p_resim))
            conn.commit()
            st.success("Proje eklendi.")

conn.close()