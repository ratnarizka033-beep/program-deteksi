import time
import random

def pembuka():
    print("="*40)
    print("🎮 SELAMAT DATANG DI GAME DORAEMON 🎮")
    print("="*40)
    nama = input("Masukkan nama kamu: ")
    print(f"\nHalo {nama}! Doraemon butuh bantuanmu untuk menolong Nobita!")
    time.sleep(1)
    print("\nKita harus menyelamatkan Nobita dari Giant! Pilih alat ajaib yang tepat!")
    return nama

def pilih_alat():
    alat = [
        "Pintu Ke Mana Saja",
        "Baling-Baling Bambu",
        "Senter Pengecil",
        "Mesin Waktu",
        "Roti Pintar"
    ]
    
    print("\nDaftar Alat Ajaib Doraemon:")
    for i, a in enumerate(alat, 1):
        print(f"{i}. {a}")
    
    while True:
        try:
            pilihan = int(input("\nPilih alat (1-5): "))
            if 1 <= pilihan <= 5:
                return alat[pilihan-1]
            else:
                print("Pilihan tidak valid! Coba lagi.")
        except ValueError:
            print("Masukkan angka yang benar!")

def hasil_misi(alat, nama):
    print("\nMenggunakan alat:", alat)
    time.sleep(1.5)
    
    hasil = random.choice(["berhasil", "gagal"])
    
    if alat == "Pintu Ke Mana Saja" and hasil == "berhasil":
        print(f"\n{nama} dan Doraemon berhasil melarikan diri dari Giant!")
    elif alat == "Baling-Baling Bambu" and hasil == "berhasil":
        print(f"\n{nama} dan Doraemon terbang tinggi dan menyelamatkan Nobita!")
    elif alat == "Senter Pengecil" and hasil == "berhasil":
        print(f"\n{nama} mengecilkan Giant dan menyelamatkan hari!")
    elif alat == "Mesin Waktu" and hasil == "berhasil":
        print(f"\n{nama} kembali ke masa lalu dan memperbaiki kesalahan Nobita!")
    elif alat == "Roti Pintar" and hasil == "berhasil":
        print(f"\n{nama} membantu Nobita jadi jenius dan membuat Giant menyerah!")
    else:
        print(f"\nSayang sekali, alat {alat} gagal digunakan dengan benar. Coba lagi nanti, {nama}!")

def main():
    while True:
        nama = pembuka()
        alat = pilih_alat()
        hasil_misi(alat, nama)
        time.sleep(1)
        lagi = input("\nApakah kamu mau main lagi? (y/n): ").lower()
        if lagi != "y":
            print("\nTerima kasih sudah bermain bersama Doraemon! 🐱‍👓")
            break

if __name__ == "__main__":
    main()
