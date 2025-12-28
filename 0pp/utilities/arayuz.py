# ===============================
# 1. İTHALATLAR VE BAĞIMLILIKLAR
# Gerekli kütüphaneler, günlükçü (logger),
# Arayüz ve proje sınıfları yüklenir
# ==============================

from gunlukcu import gunlukcu

from tkinter import messagebox
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk
from sosyal_hizmet_banki import SosyalHizmetBanki
from veri_yoneticisi import banklari_kaydet, banklari_yukle


# ===============================
# 2. VERİ YÜKLEME VE BAŞLANGIÇ
# Kayıtlı banklar yüklenir,
# yoksa varsayılan banklar oluşturulur
# ===============================


# ---------------- VERİ ----------------


banklar = banklari_yukle()

if not banklar:
    banklar = [
        SosyalHizmetBanki(1, "Merkez Park"),
        SosyalHizmetBanki(2, "Otogar"),
        SosyalHizmetBanki(3, "Üniversite Kampüsü")
    ]

mevcut_bank = banklar[0]

# ---------------- ARAYÜZ (GUI) ----------------

# ===============================
# 3. İŞ MANTIĞI VE KONTROLLER
# Enerji üretimi, kullanım,
# aşırı kullanım kontrolü ve günlükleme (logging)
# ===============================

def asiri_kullanim_uyarisi_kontrol_et():
    if mevcut_bank.kullanim_dakikasi > 200:
        messagebox.showwarning(
            "aşırı kullanım!!!!",
            f"bank {mevcut_bank.bank_id} aşırı kullanılıyor !\n"
            f"kullanım: {mevcut_bank.kullanim_dakikasi} dk\n"

        )
        gunlukcu.uyari_kaydet(
            f"bank {mevcut_bank.bank_id} aşırı kullanımda"
        )


def etiketleri_guncelle():
    enerji_etiketi.config(text=f"Enerji: {mevcut_bank.enerji:.2f}")
    kullanim_etiketi.config(text=f"Kullanım: {mevcut_bank.kullanim_dakikasi} dk")
    banklari_kaydet(banklar)

    asiri_kullanim_uyarisi_kontrol_et()


    # 4. GRAFİK VE GÖRSELLEŞTİRME
    # Bankların enerji geçmişi
    # matplotlib ile çizilir


def enerji_grafigini_goster():
    enerjiler = [bank.enerji for bank in banklar]
    id_listesi = [bank.bank_id for bank in banklar]

    plt.plot(mevcut_bank.enerji_gecmisi)
    plt.title(f"Bank: {mevcut_bank.bank_id} enerji grafiği")
    plt.xlabel("zaman")
    plt.ylabel("enerji")
    plt.grid(True)
    plt.show(block=True)


def bank_degistir(olay):

    global mevcut_bank
    indeks = bank_seçici.current()
    mevcut_bank = banklar[indeks]
    etiketleri_guncelle()


def enerji_uret():
    mevcut_bank.enerji_uret(10)
    etiketleri_guncelle()


def banki_kullan():
    mevcut_bank.enerji_tuket(30)
    etiketleri_guncelle()


def telefon_sarj_et():
    mevcut_bank.telefon_sarj_et(20)
    etiketleri_guncelle()


# 5. GRAFİK ARAYÜZ (GUI)
# Tkinter ile kullanıcı
# kontrol paneli oluşturulur
# ===============================


# ---------------- PENCERE ----------------

pencere = tk.Tk()
pencere.title("Akıllı Bank Yönetim Paneli")
pencere.geometry("400x350")

baslik = tk.Label(pencere, text="🪑 Akıllı Bank Sistemi", font=("Arial", 16, "bold"))
baslik.pack(pady=10)

bank_seçici = ttk.Combobox(
    pencere,
    values=[f"Bank {b.bank_id} - {b.konum}" for b in banklar],
    state="readonly"
)

bank_seçici.current(0)
bank_seçici.bind("<<ComboboxSelected>>", bank_degistir)
bank_seçici.pack(pady=5)


enerji_etiketi = tk.Label(pencere, font=("Arial", 11))
enerji_etiketi.pack(pady=5)


kullanim_etiketi = tk.Label(pencere, font=("Arial", 11))
kullanim_etiketi.pack(pady=5)


def bir_saat_gecir():
    mevcut_bank.gunes_enerjisi_uret()
    etiketleri_guncelle()

tk.Button(pencere, text=" Güneşten Enerji Üret", command=enerji_uret).pack(pady=5)
tk.Button(pencere, text=" Bankı Kullan", command=banki_kullan).pack(pady=5)
tk.Button(pencere, text=" Telefon Şarj Et", command=telefon_sarj_et).pack(pady=5)
tk.Button(
    pencere,
    text="Enerji Grafiği ",
    command= enerji_grafigini_goster

).pack(pady=5)


def sistem_raporu_goster():
    # Mevcut bankın override edilmiş durum_kontrolu metodunu çağırır
    rapor = mevcut_bank.durum_kontrolu()
    messagebox.showinfo("Bank Sağlık Raporu", f"Konum: {mevcut_bank.konum}\n\nDurum: {rapor}")


tk.Button(
    pencere,
    text="Sistem Sağlık Raporu",
    command=sistem_raporu_goster,
    bg="#e1f5fe"
).pack(pady=5)




def sarj_butonu():
    mevcut_bank.telefon_sarj_et(20)
    gunlukcu.kaydet("Telefon şarj edildi")
    etiketleri_guncelle()
    asiri_kullanim_uyarisi_kontrol_et()


def banki_kullan():
    mevcut_bank.banki_kullan(30)
    gunlukcu.kaydet("bank kullanıldı")
    etiketleri_guncelle()
    asiri_kullanim_uyarisi_kontrol_et()





etiketleri_guncelle()

pencere.mainloop()