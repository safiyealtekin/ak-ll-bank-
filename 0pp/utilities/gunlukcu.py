import logging

class Gunlukcu:
    def kaydet(self, mesaj):
        """Genel bilgi mesajlarını konsola yazdırır."""
        print(mesaj)

    def uyari_kaydet(self, mesaj):
        """Uyarı mesajlarını özel bir simgeyle konsola yazdırır."""
        print(f"⚠️ UYARI: {mesaj}")

# Uygulama genelinde kullanılacak günlükçü nesnesi
gunlukcu = Gunlukcu()