print("=== AKILLI GÜVENLİK KAPISI ===")

# Kullanıcıdan rol ve güvenlik derecesini al
rol = input("Rolünüzü giriniz: ")
guvenlik = input("Güvenlik derecenizi giriniz: ")

# Rol bilgisini küçük harfe çevir ve Türkçe karakterleri sadeleştir
rol = rol.strip().lower()
rol = rol.replace("ı", "i")
rol = rol.replace("ö", "o")
rol = rol.replace("ü", "u")
rol = rol.replace("ş", "s")
rol = rol.replace("ğ", "g")
rol = rol.replace("ç", "c")

# Yönetici kontrolü
if rol == "yonetici":
    print("Erişim izni verildi.")
    print("Hoş Geldiniz Sayın Yönetici.")

# Personel kontrolü
elif rol == "personel":
    if guvenlik.isdigit():
        guvenlik = int(guvenlik)

        if guvenlik >= 3:
            print("Erişim izni verildi.")
            print("Laboratuvar alanına geçebilirsiniz.")
        else:
            print("Erişim engellendi.")
            print("Yetersiz güvenlik derecesi!")
    else:
        print("Hatalı güvenlik derecesi!")

# Tanımsız rol kontrolü
else:
    print("Hatalı rol tanımlaması!")
    print("Güvenlik protokolü devreye girdi.")
