class Kitap:
    def __init__(self, kitap_adi, yazar_adi, yayin_yili):
        self.kitap_adi = kitap_adi
        self.yazar_adi = yazar_adi
        self.yayin_yili = yayin_yili

    def __str__(self):
        return f"{self.kitap_adi} - {self.yazar_adi} ({self.yayin_yili})"


class Kutuphane:
    def __init__(self):
        self.kitap_listesi = []

    def kitap_ekle(self, kitap):
        self.kitap_listesi.append(kitap)
        print("\nKitap eklendi.")

    def kitap_sil(self, kitap_adi):
        for kitap in self.kitap_listesi:
            if kitap.kitap_adi.lower() == kitap_adi.lower():
                self.kitap_listesi.remove(kitap)
                print("\nKitap silindi.")
                return
        print("\nKitap bulunamadı.")

    def ada_gore_ara(self, aranan_ad):
        bulunanlar = []
        for kitap in self.kitap_listesi:
            if aranan_ad.lower() in kitap.kitap_adi.lower():
                bulunanlar.append(kitap)

        if bulunanlar:
            print("\nBulunan kitaplar:")
            for kitap in bulunanlar:
                print(kitap)
        else:
            print("\nEşleşen kitap yok.")

    def yazara_gore_ara(self, aranan_yazar):
        bulunanlar = []
        for kitap in self.kitap_listesi:
            if aranan_yazar.lower() in kitap.yazar_adi.lower():
                bulunanlar.append(kitap)

        if bulunanlar:
            print("\nYazara ait kitaplar:")
            for kitap in bulunanlar:
                print(kitap)
        else:
            print("\nBu yazara ait kitap yok.")

    def kitaplari_listele(self):
        if self.kitap_listesi:
            print("\nKütüphanedeki kitaplar:")
            for kitap in self.kitap_listesi:
                print(kitap)
        else:
            print("\nKütüphane boş.")


def programi_calistir():
    kutuphane = Kutuphane()

    while True:
        print("\nKÜTÜPHANE YÖNETİM PROGRAMI")
        print("1. Kitap ekle")
        print("2. Kitap sil")
        print("3. Kitap ara (ada göre)")
        print("4. Kitap ara (yazara göre)")
        print("5. Kitapları listele")
        print("6. Çıkış")

        secim = input("Seçiminiz (1-6): ")

        if secim == "1":
            kitap_adi = input("Kitap adı: ")
            yazar_adi = input("Yazar adı: ")
            yayin_yili = input("Yayın yılı: ")
            yeni_kitap = Kitap(kitap_adi, yazar_adi, yayin_yili)
            kutuphane.kitap_ekle(yeni_kitap)

        elif secim == "2":
            kitap_adi = input("Silinecek kitap adı: ")
            kutuphane.kitap_sil(kitap_adi)

        elif secim == "3":
            aranan_ad = input("Aranan kitap adı: ")
            kutuphane.ada_gore_ara(aranan_ad)

        elif secim == "4":
            aranan_yazar = input("Aranan yazar adı: ")
            kutuphane.yazara_gore_ara(aranan_yazar)

        elif secim == "5":
            kutuphane.kitaplari_listele()

        elif secim == "6":
            print("\nProgram sonlandırıldı.")
            break

        else:
            print("\nGeçersiz seçim.")


programi_calistir()