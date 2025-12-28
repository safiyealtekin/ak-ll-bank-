from sosyal_hizmet_banki import SosyalHizmetBanki
from depo import SosyalHizmetDeposu
from servis import SosyalHizmetYoneticisi

"""→ Bankları saklayacak depo (repository) ve tüm iş kurallarını yönetecek yönetici (manager) oluşturulur."""


depo = SosyalHizmetDeposu()
yonetici = SosyalHizmetYoneticisi(depo)


"""İki akıllı bank oluşturulur ve güneş enerjisi üretimi simüle edilir"""


bank1 = SosyalHizmetBanki(1, "Merkez Park")
bank2 = SosyalHizmetBanki(2, "Otogar Çevresi")

bank1.enerji_uret(12)
bank2.enerji_uret(8)

yonetici.bank_kaydet(bank1)
yonetici.bank_kaydet(bank2)

"""Kullanım verileri işlenir, bank bilgileri gösterilir ve günlük rapor oluşturulur."""


yonetici.kullanim_verisi_isle(bank1, 220)
yonetici.kullanim_verisi_isle(bank2, 90)

bank1.bilgi_ekranini_goster()
bank2.bilgi_ekranini_goster()

yonetici.gunluk_rapor_olustur()