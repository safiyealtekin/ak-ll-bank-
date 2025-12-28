# 1. JSON dosyası ile veri okuma/yazma için gerekli kütüphaneler

import json
import os
from sosyal_hizmet_banki import SosyalHizmetBanki

# 2. Bank verilerinin kaydedileceği dosya adı

VERI_DOSYASI = "banklar.json"

# 3. Tüm bank nesnelerini JSON dosyasına kaydeder

def banklari_kaydet(banklar):

    # Bank nesnelerini sözlük (dict) formatına çevirir

    veri = [bank.to_dict() for bank in banklar]
    with open(VERI_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f, indent=4, ensure_ascii=False)


def banklari_yukle():
    # Dosya yoksa boş liste döndürülür

    if not os.path.exists(VERI_DOSYASI):
        return []

    with open(VERI_DOSYASI, "r", encoding="utf-8") as f:
        veri = json.load(f)

        # JSON verilerini SosyalHizmetBanki nesnelerine dönüştürür

    return [SosyalHizmetBanki.from_dict(oge) for oge in veri]