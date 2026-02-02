import streamlit as st
import sqlite3
import os
from datetime import datetime

# ==========================================
# 1. SAYFA AYARLARI VE CSS
# ==========================================
st.set_page_config(page_title="Dijital Merkez v2", layout="wide")

def load_assets():
    # CSS dosyasını oku ve ekle
    if os.path.exists("style.css"):
        with open("style.css", "r", encoding="utf-8") as f:
            css_content = f.read()
            st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
    
    # JS dosyasını oku ve ekle
    if os.path.exists("script.js"):
        with open("script.js", "r", encoding="utf-8") as f:
            js_content = f.read()
            st.markdown(f"<script>{js_content}</script>", unsafe_allow_html=True)

# ==========================================
# 2. VERİTABANI KURULUMU
# ==========================================
def veri_tabani_kur():
    conn = sqlite3.connect('dernek_merkez.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS uyeler (id INTEGER PRIMARY KEY AUTOINCREMENT, isim TEXT, eposta TEXT, sifre TEXT, onayli INTEGER DEFAULT 1, yetki TEXT DEFAULT 'Üye')''')
    c.execute('''CREATE TABLE IF NOT EXISTS haberler (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT, icerik TEXT, tarih TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS mesajlar (id INTEGER PRIMARY KEY AUTOINCREMENT, isim TEXT, mesaj TEXT, tarih TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS sehitler (id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT, tarih TEXT, bilgi TEXT, resim TEXT)''')
    conn.commit()
    conn.close()

load_assets()
veri_tabani_kur()

# ==========================================
# 3. OTURUM YÖNETİMİ
# ==========================================
if 'giris_basarili' not in st.session_state:
    st.session_state.giris_basarili = False

# ==========================================
# 4. GİRİŞ VE KAYIT EKRANI
# ==========================================
if not st.session_state.giris_basarili:
    st.title("🏛️ Dijital Merkez Giriş")
    tab_g, tab_k = st.tabs(["🔑 Giriş Yap", "📝 Kayıt Ol"])

    with tab_g:
        mail = st.text_input("E-posta")
        sifre = st.text_input("Şifre", type="password")
        
        if st.button("Sisteme Gir"):
            # ÖZEL ADMİN KONTROLÜ
            if mail == "admin" and sifre == "1234":
                st.session_state.giris_basarili = True
                st.session_state.kullanici_ad = "Kral Yönetici"
                st.session_state.kullanici_rol = "Başkan"
                st.rerun()
            
            # NORMAL KULLANICI KONTROLÜ
            conn = sqlite3.connect('dernek_merkez.db')
            c = conn.cursor()
            c.execute("SELECT * FROM uyeler WHERE eposta=? AND sifre=?", (mail, sifre))
            user = c.fetchone()
            conn.close()
            if user:
                st.session_state.giris_basarili = True
                st.session_state.kullanici_ad = user[1]
                st.session_state.kullanici_rol = user[5]
                st.rerun()
            else:
                st.error("Hatalı giriş bilgileri!")

    with tab_k:
        y_ad = st.text_input("Ad Soyad")
        y_mail = st.text_input("E-posta Adresi")
        y_sifre = st.text_input("Şifre Belirleyin", type="password")
        if st.button("Kayıt Ol"):
            conn = sqlite3.connect('dernek_merkez.db')
            c = conn.cursor()
            try:
                c.execute("INSERT INTO uyeler (isim, eposta, sifre, onayli, yetki) VALUES (?,?,?,1,'Üye')", (y_ad, y_mail, y_sifre))
                conn.commit()
                st.success("Kaydınız yapıldı, giriş yapabilirsiniz.")
            except: st.error("E-posta zaten kayıtlı.")
            conn.close()

# ==========================================
# 5. ANA UYGULAMA PANELİ
# ==========================================
else:
    menu = ["Ana Sayfa", "Biz Kimiz?", "Eğitimler", "Projelerimiz", "Haberler", "Şehitler Köşesi", "Mesaj Duvarı"]
    if st.session_state.kullanici_rol == "Başkan":
        menu.append("🛡️ Yönetim Paneli")
    
    choice = st.sidebar.selectbox("Menü", menu)
    if st.sidebar.button("Çıkış"):
        st.session_state.giris_basarili = False
        st.rerun()

    conn = sqlite3.connect('dernek_merkez.db')
    c = conn.cursor()

    # --- ANA SAYFA ---
    if choice == "Ana Sayfa":
        st.title("🏛️ Dijital Merkez")
        st.markdown(f"### Hoş Geldiniz, {st.session_state.kullanici_ad}!")
        st.image("https://images.unsplash.com/photo-1517048676732-d65bc937f952?auto=format&fit=crop&w=800&q=80", use_container_width=True)

    # --- BİZ KİMİZ ---
    elif choice == "Biz Kimiz?":
        st.title("🤝 Biz Kimiz?")
        st.markdown("<div class='content-card'><h4>Dernek Tarihçesi</h4><p>Milli ve manevi değerler etrafında birleşmiş, yardımlaşmayı esas alan bir topluluğuz.</p></div>", unsafe_allow_html=True)

    # --- EĞİTİMLER ---
    elif choice == "Eğitimler":
        st.title("📚 Eğitimler")
        st.info("Eğitimlerimiz yakında burada detaylandırılacaktır.")

    # --- PROJELERİMİZ ---
    elif choice == "Projelerimiz":
        st.title("🚀 Projelerimiz")
        st.write("- **Öğrenci Desteği**\n- **Kültür Gezileri**\n- **Teknoloji Atölyeleri**")

    # --- HABERLER ---
    elif choice == "Haberler":
        st.title("📰 Haberler")
        c.execute("SELECT * FROM haberler ORDER BY id DESC")
        data = c.fetchall()
        for h in data:
            st.markdown(f"<div class='content-card'><h3>{h[1]}</h3><small>{h[3]}</small><p>{h[2]}</p></div>", unsafe_allow_html=True)

    # --- ŞEHİTLER KÖŞESİ ---
    elif choice == "Şehitler Köşesi":
        st.title("🇹🇷 Şehitler Köşesi")
        c.execute("SELECT * FROM sehitler ORDER BY id DESC")
        data = c.fetchall()
        for s in data:
            col_a, col_b = st.columns([1,4])
            with col_a:
                if s[4]: st.image(s[4], use_container_width=True)
            with col_b:
                st.subheader(s[1])
                st.write(f"**Tarih:** {s[2]}")
                st.write(s[3])
                st.divider()

    # --- MESAJ DUVARI ---
    elif choice == "Mesaj Duvarı":
        st.title("💬 Mesaj Duvarı")
        with st.form("mesaj_gonder"):
            txt = st.text_area("Mesajınız")
            if st.form_submit_button("Paylaş"):
                c.execute("INSERT INTO mesajlar (isim, mesaj, tarih) VALUES (?,?,?)", (st.session_state.kullanici_ad, txt, datetime.now().strftime("%d.%m.%Y %H:%M")))
                conn.commit(); st.rerun()
        
        c.execute("SELECT * FROM mesajlar ORDER BY id DESC")
        for m in c.fetchall():
            st.write(f"**{m[1]}** ({m[3]}): {m[2]}")
            st.divider()

    # ==========================================
    # 6. YÖNETİM PANELİ (TAM YETKİ)
    # ==========================================
    elif choice == "🛡️ Yönetim Paneli":
        st.title("🛡️ Yönetim Merkezi")
        t_uye, t_haber, t_sehit, t_mesaj = st.tabs(["👥 Üyeler", "📰 Haber Ekle", "🇹🇷 Şehit Ekle", "🗑️ Mesaj Denetimi"])
        
        with t_uye:
            st.subheader("Üye Listesi ve Silme")
            c.execute("SELECT id, isim, eposta, yetki FROM uyeler")
            for u in c.fetchall():
                c1, c2, c3 = st.columns([2,2,1])
                c1.write(u[1])
                c2.write(u[2])
                if u[3] != "Başkan":
                    if c3.button("Sil", key=f"u_sil_{u[0]}"):
                        c.execute("DELETE FROM uyeler WHERE id=?", (u[0],))
                        conn.commit(); st.rerun()
                else:
                    c3.write("🛡️")

        with t_haber:
            st.subheader("Yeni Haber Yayınla")
            h_baslik = st.text_input("Haber Başlığı")
            h_icerik = st.text_area("Haber İçeriği")
            if st.button("Yayınla"):
                c.execute("INSERT INTO haberler (baslik, icerik, tarih) VALUES (?,?,?)", (h_baslik, h_icerik, datetime.now().strftime("%d.%m.%Y")))
                conn.commit(); st.success("Haber başarıyla eklendi!")

        with t_sehit:
            st.subheader("Şehit Kaydı Oluştur")
            s_ad = st.text_input("Şehit Adı Soyadı")
            s_tarih = st.text_input("Şehadet Tarihi")
            s_bilgi = st.text_area("Kısa Biyografi")
            s_resim = st.text_input("Resim URL'si")
            if st.button("Kaydet"):
                c.execute("INSERT INTO sehitler (ad, tarih, bilgi, resim) VALUES (?,?,?,?)", (s_ad, s_tarih, s_bilgi, s_resim))
                conn.commit(); st.success("Şehit kaydı eklendi!")

        with t_mesaj:
            st.subheader("Duvar Temizliği")
            c.execute("SELECT id, isim, mesaj FROM mesajlar ORDER BY id DESC")
            for m in c.fetchall():
                col1, col2 = st.columns([4,1])
                col1.write(f"**{m[1]}:** {m[2]}")
                if col2.button("Sil", key=f"m_sil_{m[0]}"):
                    c.execute("DELETE FROM mesajlar WHERE id=?", (m[0],))
                    conn.commit(); st.rerun()

    conn.close()