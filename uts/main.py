from utils import *
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

while True:
    clear()

    print("=== MENU BANGUN RUANG ===")
    print("1. Kubus")
    print("2. Balok")
    print("3. Kerucut")
    print("4. Tabung")
    print("5. Bola")
    print("6. Limas Segiempat")
    print("7. Limas Segitiga")
    print("8. Limas Belah Ketupat")
    print("9. Limas Trapesium")
    print("10. Prisma Segitiga")
    print("11. Prisma Segiempat")
    print("12. Keluar")

    pilih = input("Pilih bangun ruang: ")

    if pilih == "12":
        clear()
        print("Program selesai. Terima kasih 🙏")
        break

    elif pilih == "1":
        sisi = float(input("Masukkan sisi: "))
        print("\nVolume kubus:", volume_kubus(sisi))
        print("Luas permukaan kubus:", luas_permukaan_kubus(sisi))

    elif pilih == "2":
        p = float(input("Masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        t = float(input("Masukkan tinggi: "))
        print("\nVolume balok:", volume_balok(p, l, t))
        print("Luas permukaan balok:", luas_permukaan_balok(p, l, t))
        
    elif pilih == "3":
        r = float(input("Masukkan jari-jari: "))
        t = float(input("Masukkan tinggi: "))
        s = float(input("Masukkan garis pelukis: "))
        print("\nVolume kerucut:", volume_kerucut(r, t))
        print("Luas permukaan kerucut:", luas_permukaan_kerucut(r, s))

    elif pilih == "4":
        r = float(input("Masukkan jari-jari: "))
        t = float(input("Masukkan tinggi: "))
        print("\nVolume tabung:", volume_tabung(r, t))
        print("Luas permukaan tabung:", luas_permukaan_tabung(r, t))

    elif pilih == "5":
        r = float(input("Masukkan jari-jari: "))
        print("\nVolume bola:", volume_bola(r))
        print("Luas permukaan bola:", luas_permukaan_bola(r))

    elif pilih == "6":
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        ls = float(input("Masukkan luas selimut: "))
        print("\nVolume limas segiempat:", volume_limas_segiempat(la, t))
        print("Luas permukaan limas segiempat:", luas_permukaan_limas_segiempat(la, ls))

    elif pilih == "7":
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        ls = float(input("Masukkan luas selimut: "))
        print("\nVolume limas segitiga:", volume_limas_segitiga(la, t))
        print("Luas permukaan limas segitiga:", luas_permukaan_limas_segitiga(la, ls))

    elif pilih == "8":
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        ls = float(input("Masukkan luas selimut: "))
        print("\nVolume limas belah ketupat:", volume_limas_belahketupat(la, t))
        print("Luas permukaan limas belah ketupat:", luas_permukaan_limas_belahketupat(la, ls))

    elif pilih == "9":
        la = float(input("Masukkan luas alas: "))
        t = float(input("Masukkan tinggi: "))
        ls = float(input("Masukkan luas selimut: "))
        print("\nVolume limas trapesium:", volume_limas_trapesium(la, t))
        print("Luas permukaan limas trapesium:", luas_permukaan_limas_trapesium(la, ls))

    elif pilih == "10":
        la = float(input("Masukkan luas alas: "))
        ka = float(input("Masukkan keliling alas: "))
        t = float(input("Masukkan tinggi: "))
        print("\nVolume prisma segitiga:", volume_prisma_segitiga(la, t))
        print("Luas permukaan prisma segitiga:", luas_permukaan_prisma_segitiga(la, ka, t))

    elif pilih == "11":
        la = float(input("Masukkan luas alas: "))
        ka = float(input("Masukkan keliling alas: "))
        t = float(input("Masukkan tinggi: "))
        print("\nVolume prisma segiempat:", volume_prisma_segiempat(la, t))
        print("Luas permukaan prisma segiempat:", luas_permukaan_prisma_segiempat(la, ka, t))

    else:
        print("\nPilihan tidak tersedia!")

    input("\nTekan Enter untuk kembali ke menu...")