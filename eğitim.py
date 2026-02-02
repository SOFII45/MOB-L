import streamlit as st
import sqlite3

st.set_page_config(page_title="Eğitimler", layout="centered")

st.markdown("""
    <style>
    .edu-item {
        background: #FFFFFF;
        border-left: 6px solid #FACC15;
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 15px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    .edu-title {
        font-weight: bold;
        font-size: 16px;
        color: #1F2937;
    }
    .edu-meta {
        font-size: 12px;
        color: #9CA3AF;
    }
    .play-btn {
        background: #FACC15;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #1E3A8A;
        font-size: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align: center; color: #1E3A8A;'>📚 Bilgi Ocakta</h2>", unsafe_allow_html=True)

conn = sqlite3.connect('dernek_merkez.db')
egitimler = conn.execute("SELECT baslik, icerik, tarih FROM egitimler").fetchall()
conn.close()

for baslik, icerik, tarih in egitimler:
    st.markdown(f"""
        <div class="edu-item">
            <div>
                <div class="edu-title">{baslik}</div>
                <div class="edu-meta">📅 {tarih} | 📖 {icerik[:50]}...</div>
            </div>
            <div class="play-btn">▶</div>
        </div>
    """, unsafe_allow_html=True)