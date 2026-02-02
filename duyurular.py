import streamlit as st
import sqlite3

st.set_page_config(page_title="Haberler", layout="centered")

# KARANLIK VE GÖRSEL ODAKLI CSS
st.markdown("""
    <style>
    /* Arka Planı Koyu Yapalım */
    [data-testid="stAppViewContainer"] {
        background-color: #0F172A;
    }
    
    /* Haber Kartı Konteyneri */
    .news-card {
        background: #1E293B;
        border-radius: 20px;
        overflow: hidden;
        margin-bottom: 30px;
        border: 1px solid rgba(255,255,255,0.1);
        transition: 0.3s;
    }
    
    /* Haber Resmi - Tam Genişlik */
    .news-img {
        width: 100%;
        height: 250px;
        object-fit: cover;
    }
    
    .news-content {
        padding: 20px;
        color: white;
    }
    
    .news-badge {
        background: #3B82F6;
        color: white;
        padding: 4px 12px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: bold;
        text-transform: uppercase;
    }
    
    .news-title {
        font-size: 20px;
        font-weight: bold;
        margin-top: 10px;
        line-height: 1.3;
    }
    
    .news-date {
        font-size: 12px;
        color: #94A3B8;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align: center; color: white;'>📢 GÜNCEL AKIŞ</h2>", unsafe_allow_html=True)

# Veritabanı Bağlantısı
conn = sqlite3.connect('dernek_merkez.db')
# Tabloda 'resim' sütunu olduğunu varsayıyoruz (Panelden ekleyeceğiz)
c = conn.cursor()
c.execute("SELECT baslik, icerik, tarih, resim FROM haberler ORDER BY id DESC")
haberler = c.fetchall()
conn.close()

if haberler:
    for baslik, icerik, tarih, resim in haberler:
        # Resim yoksa varsayılan karizmatik bir görsel koyalım
        img_url = resim if resim else "https://images.unsplash.com/photo-1555066931-4365d14bab8c"
        
        st.markdown(f"""
            <div class="news-card">
                <img src="{img_url}" class="news-img">
                <div class="news-content">
                    <span class="news-badge">AKTÜEL</span>
                    <div class="news-title">{baslik}</div>
                    <div class="news-date">📅 {tarih}</div>
                    <p style='color: #CBD5E1; font-size: 14px; margin-top: 10px;'>{icerik[:150]}...</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
else:
    st.info("Henüz bir içerik girilmemiş.")

st.write("<br><br><br>", unsafe_allow_html=True)