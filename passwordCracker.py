import time

# Karakter setleri
letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
chars = letters + numbers

#  Şifre kontrolü
def check_password(guess, password):
    return guess == password

#  Kombinasyon üretici (Recursive + Generator ile RAM dostu)
# result.append yerine 'yield' kullanarak hafızanın çökmesini engelledik.
def generate_passwords(charset, length, current=""):
    if length == 0:
        yield current
        return

    for char in charset:
        yield from generate_passwords(charset, length - 1, current + char)

#  Brute force saldırı
def bruteforce_attack(password, charset, length, max_attempt=100000000000000):
    attempts = 0
    # Jeneratörlerin len() özelliği olmadığı için toplam kombinasyonu matematikle buluyoruz
    total_combinations = len(charset) ** length 
    start_time = time.time()

    # all_passwords artık devasa bir liste değil, anlık üreten hafif bir jeneratör
    generator = generate_passwords(charset, length)

    for guess in generator:
        attempts += 1
        
        # Ekrana yazdırma (I/O) darboğazını çözdük: Sadece 5000'de bir ekrana basıyor
        if attempts % 5000 == 0 or attempts == 1:
            print(f"Deneme ({attempts}): {guess}")

        if check_password(guess, password):
            end_time = time.time()
            return {
                "found": True,
                "password": guess,
                "attempts": attempts,
                "time": end_time - start_time,
                "total": total_combinations
            }

        if attempts >= max_attempt:
            break

    end_time = time.time()
    return {
        "found": False,
        "attempts": attempts,
        "time": end_time - start_time,
        "total": total_combinations
    }

#  İstatistik
def statistics(result):
    print("\n" + "="*30)
    print("  İSTATİSTİKLER")
    print("="*30)

    if result["found"]:
        print("  Şifre bulundu!")
        print("  Şifre:", result["password"])
    else:
        print(" Şifre bulunamadı (veya limite takıldı)!")

    print(" Deneme sayısı:", result["attempts"])
    print(" Toplam kombinasyon:", result["total"])
    print(" Süre: {:.4f} saniye".format(result["time"]))

    success_rate = (result["attempts"] / result["total"]) * 100
    print(" Tarama oranı: {:.4f}%".format(success_rate))
    print("="*30)

#  Kullanıcı seçimleri
def main():
    print("""
    *****************************************
    *   PASSWORD CRACKER SIMULATOR v1.0    *
    *****************************************
    """)
    password = input("Kırılmasını istediğiniz şifreyi girin: ")

    print("\nKarakter türü seç:")
    print("1 → Sadece sayılar")
    print("2 → Sadece harfler")
    print("3 → Karışık")

    choice = input("Seçim: ")

    if choice == "1":
        charset = numbers
    elif choice == "2":
        charset = letters
    else:
        charset = chars

    print("\nUzunluk seç:")
    print("1 → 3 karakter")
    print("2 → 4 karakter")
    print("3 → 5 karakter")

    length_choice = input("Seçim: ")

    if length_choice == "1":
        length = 3
    elif length_choice == "2":
        length = 4
    else:
        length = 5

    print("\n[] Brute Force saldırısı başlatılıyor...\n")
    result = bruteforce_attack(password, charset, length)

    statistics(result)

#  Program başlat
if __name__ == "__main__":
    main()