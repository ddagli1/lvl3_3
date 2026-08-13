import sqlite3

# 1. Veri tabanını hazırlar ve tablo yoksa oluşturur
def veritabani_hazirla():
    baglanti = sqlite3.connect("kariyerler.db")
    imlec = baglanti.cursor()
    
    # 'meslekler' tablosunu oluşturuyoruz
    imlec.execute('''
        CREATE TABLE IF NOT EXISTS meslekler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            isim TEXT,
            bilgi TEXT
        )
    ''')
    
    # Eğer tablo boşsa örnek birkaç meslek ekleyelim
    imlec.execute("SELECT COUNT(*) FROM meslekler")
    if imlec.fetchone()[0] == 0:
        ornekler = [
            ("Oyun Tasarımcısı", "Kendi oyun dünyalarını ve kurallarını yazarsın."),
            ("Yapay Zeka Eğitmeni", "Robotlara ve bilgisayarlara yeni şeyler öğretirsin."),
            ("Nitelikli Kahve Uzmanı", "Kahve çekirdeklerinin en lezzetli tariflerini bulursun.")
        ]
        imlec.executemany("INSERT INTO meslekler (isim, bilgi) VALUES (?, ?)", ornekler)
        baglanti.commit()
        
    baglanti.close()

# 2. Bütün meslekleri sqlite3 ile çekip liste olarak verir
def meslekleri_getir():
    baglanti = sqlite3.connect("kariyerler.db")
    imlec = baglanti.cursor()
    
    imlec.execute("SELECT isim, bilgi FROM meslekler")
    veri = imlec.fetchall() # Tum satirlari alir
    
    baglanti.close()
    return veri