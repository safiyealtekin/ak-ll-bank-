
class SosyalHizmetDeposu:
    """
    Sosyal hizmetler ve akıllı banklardan gelen
    bildirimleri saklayan geçici (in-memory) veri tabanı.
    """

    def __init__(self):
        self.banklar = []
        self.bildirimler = []
        self.kullanim_kayitlari = []

    def bank_ekle(self, bank):

        """Yeni akıllı bank kaydı ekler."""

        self.banklar.append(bank)

    def kullanim_kaydet(self, bank_id: int, dakika: int):

        """Bank kullanım bilgisini kaydeder."""

        self.kullanim_kayitlari.append({
            "bank_id": bank_id,
            "dakika": dakika
        })

    def bildirim_ekle(self, bank_id: int, mesaj: str):

        """Sosyal hizmet bildirimi ekler."""

        self.bildirimler.append({
            "bank_id": bank_id,
            "mesaj": mesaj
        })

    def banka_gore_bildirim_getir(self, bank_id: int):
        """Belirli bir banka ait bildirimleri getirir."""
        return [
            b for b in self.bildirimler
            if b["bank_id"] == bank_id
        ]

    def tum_bildirimleri_getir(self):
        """Tüm sosyal hizmet bildirimlerini döndürür."""
        return self.bildirimler

    def kullanim_ozetini_getir(self):
        """Tüm bankların kullanım özetini çıkarır."""
        ozet = {}
        for kayit in self.kullanim_kayitlari:
            bank_id = kayit["bank_id"]
            ozet.setdefault(bank_id, 0)
            ozet[bank_id] += kayit["dakika"]
        return ozet