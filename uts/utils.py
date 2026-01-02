import math

def volume_kubus(sisi):
    return sisi ** 3

def luas_permukaan_kubus(sisi):
    return 6 * sisi * sisi

def volume_balok(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

def luas_permukaan_balok(panjang, lebar, tinggi):
    return 2 * (panjang*lebar + panjang*tinggi + lebar*tinggi)

def volume_kerucut(jari_jari, tinggi):
    return (1/3) * math.pi * jari_jari**2 * tinggi

def luas_permukaan_kerucut(jari_jari, garis_pelukis):
    return math.pi * jari_jari * (jari_jari + garis_pelukis)

def volume_tabung(jari_jari, tinggi):
    return math.pi * jari_jari**2 * tinggi

def luas_permukaan_tabung(jari_jari, tinggi):
    return 2 * math.pi * jari_jari * (jari_jari + tinggi)

def volume_bola(jari_jari):
    return (4/3) * math.pi * jari_jari**3

def luas_permukaan_bola(jari_jari):
    return 4 * math.pi * jari_jari**2

def volume_limas_segiempat(luas_alas, tinggi):
    return (1/3) * luas_alas * tinggi

def luas_permukaan_limas_segiempat(luas_alas, luas_selimut):
    return luas_alas + luas_selimut

def volume_limas_segitiga(luas_alas, tinggi):
    return (1/3) * luas_alas * tinggi

def luas_permukaan_limas_segitiga(luas_alas, luas_selimut):
    return luas_alas + luas_selimut

def volume_limas_belahketupat(luas_alas, tinggi):
    return (1/3) * luas_alas * tinggi

def luas_permukaan_limas_belahketupat(luas_alas, luas_selimut):
    return luas_alas + luas_selimut

def volume_limas_trapesium(luas_alas, tinggi):
    return (1/3) * luas_alas * tinggi

def luas_permukaan_limas_trapesium(luas_alas, luas_selimut):
    return luas_alas + luas_selimut

def volume_prisma_segitiga(luas_alas, tinggi):
    return luas_alas * tinggi

def luas_permukaan_prisma_segitiga(luas_alas, keliling_alas, tinggi):
    return 2 * luas_alas + keliling_alas * tinggi

def volume_prisma_segiempat(luas_alas, tinggi):
    return luas_alas * tinggi

def luas_permukaan_prisma_segiempat(luas_alas, keliling_alas, tinggi):
    return 2 * luas_alas + keliling_alas * tinggi