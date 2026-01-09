import random

def simpan_skor(jumlah_tebakan):
    with open("skor_tebak_angka.txt", "a") as file:
        file.write(f"berhasil menebak dalam {jumlah_tebakan} percobaan.\n")

def game_tebak_angka():
    angka_rahasia = random.randint(1, 100)
    jumlah_tebakan = 0

    print("==game tebak angka==")
    print("tebak angka antara 1 sampai 100.")


    while True:
        try:
            tebakan = int(input("masukan tebakanmu: "))
            jumlah_tebakan += 1
            
            if tebakan < angka_rahasia:
                print("tebakan terlalu rendah! coba lagi.")
            elif tebakan > angka_rahasia:
                print("tebakan terlalu tinggi! coba lagi.")

            else:
                print(f"selamat! kamu berhasil menebak dalam {jumlah_tebakan} percobaan.")
                simpan_skor(jumlah_tebakan)
                break
        except ValueError:
            print("input tidak valid. masukan angka antara 1 sampai 100>")
            

while True:
    game_tebak_angka()
    
    ulang = input("Mau main lagi? (y/n): ").lower()
    if ulang != "y":
        print("Terima kasih sudah bermain!")
        break