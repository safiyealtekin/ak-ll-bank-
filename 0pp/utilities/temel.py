from abc import ABC, abstractmethod

"""Şehirdeki herhangi bir altyapı elemanının (bank, lamba, sensör vb.)
kullanım miktarını ve konumunu tutmak."""


class AltyapiHizmeti:
    def __init__(self, hizmet_id, konum):
        self.hizmet_id = hizmet_id
        self.konum = konum
        self.kullanim_miktari = 0

    """Sisteme yeni kullanım süresi / miktarı ekler
            Örn: bir bank 30 dakika kullanıldıysa"""

    def durum_kontrolu(self):
        """Tüm altyapı elemanları için standart kontrol."""
        durum = "Çalışıyor" if self.aktif else "Arızalı"
        return f"Hizmet {self.hizmet_id}: {durum}"



    def kullanim_ekle(self, miktar):
        self.kullanim_miktari += miktar



class AkilliBank(ABC):
    """
    Akıllı şehirde bulunan tüm bankların ortak özelliklerini
    ve davranışlarını tanımlayan soyut (abstract) sınıf.
    """

    def __init__(self, bank_id: int, konum: str):
        self.bank_id = bank_id
        self.konum = konum
        self.enerji_seviyesi = 0.0  # yüzde olarak enerji seviyesi
        self.durum = "PASIF"

    @abstractmethod
    def enerji_uret(self, gun_isigi_seviyesi: float):
        """
        Güneş paneli aracılığıyla enerji üretimini simüle eder.
        """
        pass

    @abstractmethod
    def kullanim_verisi_topla(self, dakika: int):
        """
        Bankın ne kadar süre kullanıldığını kaydeder.
        """
        pass

    def aktif_et(self):
        """Bankı aktif hale getirir."""
        self.durum = "AKTIF"

    def devre_disi_birak(self):
        """Enerji düşükse bankı pasif hale getirir."""
        self.durum = "PASIF"

    @staticmethod
    def gece_vakti_mi(saat: int) :
        """Gece saati kontrolü."""
        return saat >= 22 or saat <= 6