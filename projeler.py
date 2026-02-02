import streamlit as st
import sqlite3

st.set_page_config(page_title="Projelerimiz", layout="centered")

st.markdown("""
    <style>
    .project-card {
        background: white;
        border-radius: 25px;
        margin-bottom: 20px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        overflow: hidden;
    }
    .project-img {
        width: 100%;
        height: 200px;
        object-fit: cover;
    }
    .project-body {
        padding: 20px;
    }
    .status-tag {
        background: #D1FAE5;
        color: #065F46;
        padding: 5px 12px;
        border-radius: 10px;
        font-size: 12px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align: center; color: #1E3A8A;'>🚀 Projelerimiz</h2>", unsafe_allow_html=True)

conn = sqlite3.connect('dernek_merkez.db')
projeler = conn.execute("SELECT baslik, icerik, resim FROM projeler").fetchall()
conn.close()

for baslik, icerik, resim in projeler:
    st.markdown(f"""
        <div class="project-card">
            <img src="{resim if resim else 'https://via.placeholder.com/400x200'}" class="project-img">
            <div class="project-body">
                <span class="status-tag">DEVAM EDİYOR</span>
                <h3 style='margin-top:10px;'>{baslik}</h3>
                <p style='color:#6B7280; font-size:14px;'>{icerik}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)