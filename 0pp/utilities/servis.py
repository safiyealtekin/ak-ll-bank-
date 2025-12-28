class SosyalHizmetYoneticisi:

    """
    Akıllı banklardan gelen verileri analiz eden
    ve sosyal hizmet süreçlerini yöneten servis sınıfı.
    """


    def __init__(self, depo):
        self.depo = depo

    def bank_kaydet(self, bank):

        """Sisteme yeni akıllı bank ekler."""

        self.depo.bank_ekle(bank)

    def kullanim_verisi_isle(self, bank, dakika: int):

        """
        Bank kullanım verisini işler ve
        gerekirse sosyal hizmet bildirimi oluşturur.
        """

        bank.enerji_tuket(dakika)
        self.depo.kullanim_kaydet(bank.bank_id, dakika)

        if dakika > 180:
            self.sosyal_hizmet_uyarisi_olustur(
                bank.bank_id,
                "Uzun süreli kullanım tespit edildi"
            )

    def sosyal_hizmet_uyarisi_olustur(self, bank_id: int, neden: str):

        """
        Sosyal hizmet modülü için uyarı üretir.
        """

        mesaj = f"Sosyal hizmet önerisi: {neden}"
        self.depo.bildirim_ekle(bank_id, mesaj)

    def gunluk_rapor_olustur(self):

        """
        Günlük kullanım ve bildirim raporu üretir.
        """

        kullanim_ozeti = self.depo.kullanim_ozetini_getir()
        bildirimler = self.depo.tum_bildirimleri_getir()

        print("---- GÜNLÜK RAPOR ----")
        print("Kullanım Özetleri:")
        for bank_id, dakika in kullanim_ozeti.items():
            print(f"Bank {bank_id}: {dakika} dakika")

        print("\nOluşturulan Bildirimler:")
        for not_bilgisi in bildirimler:
            print(
                f"Bank {not_bilgisi['bank_id']} -> {not_bilgisi['mesaj']}"
            )