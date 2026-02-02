import flet as ft

def main(page: ft.Page):
    page.title = "Dernek İl Başkanlığı"
    page.theme_mode = "light"
    page.window_width = 450
    page.window_height = 800
    page.padding = 0

    # --- SAYFA İÇERİKLERİ ---

    def get_home_view():
        return ft.Column([
            ft.Container(
                content=ft.Image(
                    src="https://upload.wikimedia.org/wikipedia/tr/b/b3/Alparslan_T%C3%BCrke%C5%9F.jpg",
                    width=250, 
                    height=350,
                ),
                # Alignment hatasını önlemek için string kullandım
                alignment=ft.alignment.Alignment(0, 0), 
                padding=20
            ),
            ft.Text("ALPARSLAN TÜRKEŞ", size=24, weight="bold", color="red800", text_align="center"),
            ft.Text("(1917 - 1997)", italic=True, text_align="center"),
            ft.Container(
                content=ft.Text(
                    "Türk dünyasının bilge lideri Başbuğ Alparslan Türkeş'in izinde, "
                    "vatan ve millet sevdamızla dijital dönüşümümüzü gerçekleştiriyoruz.",
                    size=16, text_align="center"
                ), padding=20
            ),
            ft.Container(
                content=ft.Text(
                    "“Bayrağı lekelemeyin, kirletmeyin, yere düşürmeyin.”", 
                    italic=True, weight="bold", size=16, color="red700", text_align="center"
                ),
                alignment=ft.alignment.Alignment(0, 0)
            )
        ], scroll="auto", horizontal_alignment="center")

def get_martyrs_view():
    return ft.Column([
        ft.Container(
            content=ft.Text("AZİZ ŞEHİTLERİMİZ", size=22, weight="bold", color="red800"),
            padding=20,
            alignment=ft.alignment.center
        ),
        ft.Divider(height=1, color="red800"),
        ft.ListView(
            expand=True,
            spacing=10,
            padding=20,
            controls=[
                # Örnek Şehit Kartı 1
                ft.Container(
                    content=ft.Column([
                        ft.Text("P. Uzm. Çvş. Ahmet Yılmaz", weight="bold", size=18),
                        ft.Text("Şehadet Tarihi: 15 Temmuz 2016", size=14, color="grey700"),
                        ft.Text("İlimiz merkez nüfusuna kayıtlı kahramanımız, vatan savunmasında şehadet şerbetini içmiştir. Ruhu şad olsun.", size=14),
                    ]),
                    padding=15,
                    border=ft.border.all(1, "red100"),
                    border_radius=10,
                    bgcolor="red50"
                ),
                # Örnek Şehit Kartı 2
                ft.Container(
                    content=ft.Column([
                        ft.Text("J. Asb. Üçvş. Mehmet Aydın", weight="bold", size=18),
                        ft.Text("Şehadet Tarihi: 12 Mayıs 2021", size=14, color="grey700"),
                        ft.Text("Terörle mücadele operasyonunda şehit düşen yiğidimiz, dualarla anılmaktadır.", size=14),
                    ]),
                    padding=15,
                    border=ft.border.all(1, "red100"),
                    border_radius=10,
                    bgcolor="red50"
                ),
            ]
        )
    ])

    def route_change(e):
        index = e.control.selected_index
        # Ekrandaki içeriği güncellemek için sayfayı temizleyip yeniden kuruyoruz
        page.controls.clear()
        
        if index == 0:
            target = get_home_view()
        elif index == 4:
            target = get_martyrs_view()
        else:
            target = ft.Container(padding=50, content=ft.Text("Bu sayfa yapım aşamasındadır.", size=20))
        
        page.add(page.appbar, ft.Container(content=target, expand=True))
        page.update()

    # Yan Menü (Navigation Drawer) - İkon isimleri küçük harf string yapıldı
    drawer = ft.NavigationDrawer(
        on_change=route_change,
        controls=[
            ft.NavigationDrawerDestination(label="Ana Sayfa", icon="home"),
            ft.NavigationDrawerDestination(label="Biz Kimiz", icon="info"),
            ft.NavigationDrawerDestination(label="Haberler", icon="newspaper"),
            ft.NavigationDrawerDestination(label="Eğitim (UZEM/ODAK)", icon="school"),
            ft.NavigationDrawerDestination(label="Şehitlerimiz", icon="star"),
            ft.NavigationDrawerDestination(label="Sosyal Medya", icon="share"),
            ft.NavigationDrawerDestination(label="Projelerimiz", icon="assignment"),
            ft.NavigationDrawerDestination(label="Paylaşım Yeri", icon="chat"),
        ],
    )

    # Üst Bar
    page.appbar = ft.AppBar(
        title=ft.Text("Dernek Yönetimi"),
        bgcolor="red800",
        color="white",
        leading=ft.IconButton(icon="menu", on_click=lambda _: page.show_drawer(drawer))
    )
    
    # Uygulamayı ilk kez başlat
    page.add(page.appbar, ft.Container(content=get_home_view(), expand=True))

# Uygulama çalıştırma
ft.app(target=main)