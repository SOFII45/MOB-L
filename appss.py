import streamlit as st
import sqlite3

# Sayfa Ayarları
st.set_page_config(page_title="AppSpy Mobile", layout="centered", initial_sidebar_state="collapsed")

# 1. VERİTABANI İNŞA ET (Eksik tablo/sütun kalmasın)
def db_init():
    conn = sqlite3.connect('dernek_merkez.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS haberler (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT, icerik TEXT, tarih TEXT, resim TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS mesajlar (id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT, konu TEXT, icerik TEXT, tarih TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS sehitler (id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT, bilgi TEXT, resim TEXT)''')
    # Resim sütunu kontrolü (Hata almamak için)
    try: c.execute("ALTER TABLE haberler ADD COLUMN resim TEXT")
    except: pass
    conn.commit()
    conn.close()

db_init()

# 2. NAVİGASYON
anasayfa = st.Page("appss_icerik.py", title="Ana Sayfa", icon="🏠", default=True)
haberler = st.Page("pages/duyurular.py", title="Haberler", icon="📢")
sehitler = st.Page("pages/sehitler.py", title="Şehitler Köşesi", icon="🎖️")
iletisim = st.Page("pages/iletisim.py", title="İletişim", icon="📞")
login = st.Page("pages/login.py", title="Giriş Yap", icon="🔑")
panel = st.Page("pages/panel.py", title="Yönetim Paneli", icon="⚙️")

if "giris_basarili" not in st.session_state:
    st.session_state.giris_basarili = False

# Yetki Kontrolü
if st.session_state.giris_basarili and st.session_state.get("kullanici_rol") == "Başkan":
    pg = st.navigation({"Menü": [anasayfa, haberler, sehitler, iletisim], "Yönetim": [panel]})
else:
    pg = st.navigation({"Menü": [anasayfa, haberler, sehitler, iletisim], "Hesap": [login]})

pg.run()

import streamlit as st

st.markdown("""
    <style>
    [data-testid="stAppViewContainer"] { background-color: #0F172A; }
    .hero { text-align: center; padding: 40px 20px; color: white; }
    .nav-card {
        background: #1E293B; border-radius: 20px; padding: 25px;
        margin-bottom: 15px; border: 1px solid rgba(255,255,255,0.1);
        text-align: center; color: white; cursor: pointer;
    }
    .nav-card:hover { border-color: #3B82F6; }
    .icon { font-size: 40px; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>📱 APPSPY MOBILE</h1><p>Hoş geldiniz, bir kategoriyi seçin.</p></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    if st.button("📢 HABERLER"): st.switch_page("pages/duyurular.py")
    if st.button("🎖️ ŞEHİTLER"): st.switch_page("pages/sehitler.py")
with col2:
    if st.button("📞 İLETİŞİM"): st.switch_page("pages/iletisim.py")
    if st.button("🔑 GİRİŞ YAP"): st.switch_page("pages/login.py")