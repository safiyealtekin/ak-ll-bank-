
# 1. Bu dosya akıllı sosyal hizmet banklarını ve
#    şehir altyapı sayaçlarını (elektrik, su, gaz) modeller.

from temel import AltyapiHizmeti



class SosyalHizmetBanki:

    def to_dict(self):
        """Bank verisini dosyaya kaydetmek için sözlüğe (dict) çevirir."""
        return {
            "bank_id": self.bank_id,
            "konum": self.konum,
            "enerji": self.enerji,
            "kullanim_dakikasi": self.kullanim_dakikasi,
        }

    def durum_kontrolu(self):
        """
        OVERRIDE: Ana sınıftaki durum_kontrolu metodunu eziyoruz.
        Sadece aktifliğe değil, enerji seviyesine de bakıyoruz.
        """
        if not self.aktif:
            return f"Bank {self.bank_id}: Bakım Gerekiyor (Devre Dışı)"

        if self.enerji < 10:
            return f"Bank {self.bank_id}: Kritik Enerji Seviyesi (%{self.enerji})"

        return f"Bank {self.bank_id}: Aktif ve Kullanıma Uygun"

    # 3. Bankın başlangıç değerlerini belirler

    def __init__(self, bank_id, konum):

        self.bank_id = bank_id
        self.konum = konum
        self.enerji = 50
        self.maks_enerji = 100
        self.kullanim_dakikasi = 0
        self.enerji_gecmisi = []
        self.aktif = True

    # Kayıtlı veriden bank nesnesi oluşturur




    @classmethod
    def from_dict(cls, veri):
        bank = cls(
            veri["bank_id"],
            veri["konum"]
        )
        bank.enerji = veri.get("enerji", 50)
        bank.kullanim_dakikasi = veri.get("kullanim_dakikasi", 0)
        return bank

    def enerji_kaydet(self):
        """Anlık enerji seviyesini geçmiş listesine ekler."""
        self.enerji_gecmisi.append(self.enerji)

    def telefon_sarj_et(self, dakika):
        self.enerji_tuket(dakika)
        self.enerji_kaydet()

    # 4. Bankın enerji üretmesini sağlar

    def enerji_uret(self, miktar):
        self.enerji += miktar

    # 5. Bank kullanıldıkça enerji tüketilir

    def enerji_tuket(self, dakika):
        self.kullanim_dakikasi += dakika
        self.enerji -= dakika * 0.05
        self.enerji_kaydet()

    def bilgi_ekranini_goster(self):
        print(f"Bank ID: {self.bank_id}")
        print(f"Konum: {self.konum}")
        print(f"Kalan Enerji: {self.enerji:.2f}")
        print(f"Kullanım Süresi: {self.kullanim_dakikasi} dk")



    def gunes_enerjisi_uret(self, saat=1):
        uretilen = 5 * saat
        self.enerji = min(self.enerji + uretilen, self.maks_enerji)
        self.enerji_kaydet()



    def asiri_kullanim_kontrol(self):

        return self.kullanim_dakikasi > 200