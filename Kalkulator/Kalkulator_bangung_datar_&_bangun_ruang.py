
# Calculator Project

print('Kalkulator Bangun Datar dan Bangun Ruang')
print('''Pilih Kategori:
1. Bangun Datar
2. Bangun Ruang''')
kategori = int(input('Pilihanmu : '))


def menubgndtr():
    print('\nPilih Bangun Datar : ')
    print('1. Persegi')
    print('2. Persegi Panjang')
    print('3. Segitiga')
    print('4. Jajar Genjang')   
    print('5. Lingkaran')
    print('6. Trapesium')
    print('7. Belah Ketupat')
    print('8. Layang-Layang')  

def menubngrng():
    print('\nPilih Bangun Ruang : ')
    print('1. Kubus')
    print('2. Balok') 

def luasprsg(sisi):
    luas = sisi * sisi
    return luas

def luasprsgpnjg(panjang, lebar):
    luas = panjang * lebar
    return luas

def luassgtg(alas, tinggi):
    luas = 1/2 * alas * tinggi
    return luas

def luasjjrgnjng(alas, tinggi):
    luas = alas * tinggi
    return luas

def luaslngkrn(r, PI):
    luas = PI * (r **2)
    return luas

def luastrpsm(sisi_atas, sisi_bawah, tinggi):
    luas = 1/2 * (sisi_atas + sisi_bawah) * tinggi
    return luas

def luasblhketupat(diagonal1, diagonal2):
    luas = 1/2 * diagonal1 * diagonal2
    return luas

def luaslynglyng(diagonal1, diagonal2):
    luas = 1/2 * diagonal1 * diagonal2
    return luas

def volumekubus(sisi):
    Volume = sisi ** 3
    return Volume

def volumebalok(lebar, panjang, tinggi):
    Volume = lebar * panjang * tinggi
    return Volume



if (kategori == 1):
    menubgndtr() 
    pilihan_bgn_dtr = int(input('Pilihanmu : '))
        
    if pilihan_bgn_dtr == 1:
        sisi = float(input("Masukkan panjang sisi: "))
        luas = luasprsg(sisi)
        print(f"Maka Luas Persegi: {luas}")
    elif pilihan_bgn_dtr == 2:
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan panjang lebar: "))
        luas = luasprsgpnjg(panjang, lebar)
        print(f"Maka Luas Persegi Panjang: {luas}")
    elif pilihan_bgn_dtr == 3:
        alas = float(input("Masukkan panjang alas: "))
        tinggi = float(input("Masukkan panjang tinggi: "))
        luas = luassgtg(alas, tinggi)
        print(f"Maka Luas Segitiga: {luas}")
    elif pilihan_bgn_dtr == 4:
        alas = float(input("Masukkan panjang alas: "))
        tinggi = float(input("Masukkan panjang tinggi: "))
        luas =  luasjjrgnjng(alas, tinggi)
        print(f"Maka Luas Jajar Genjang: {luas}")
    elif pilihan_bgn_dtr == 5:
        r = float(input("Masukkan panjang Jari2: "))
        PI = 3.14
        luas = luaslngkrn(r, PI)
        print(f"Maka Luas Lingkaran: {luas}")
    elif pilihan_bgn_dtr == 6:
        sisi_atas = float(input("Masukkan panjang sisi atas: "))
        sisi_bawah = float(input("Masukkan panjang sisi bawah: "))
        tinggi = float(input("Masukkan panjang tinggi: "))
        luas = luastrpsm(sisi_atas, sisi_bawah, tinggi)
        print(f"Maka Luas Trapesium: {luas}")
    elif pilihan_bgn_dtr == 7:
        diagonal1 = float(input("Masukkan panjang diagonal1: "))
        diagonal2 = float(input("Masukkan panjang diagonal2: "))
        luas = luasblhketupat(diagonal1, diagonal2)
        print(f"Maka Luas Belah Ketupat: {luas}")
    elif pilihan_bgn_dtr == 8:
        diagonal1 = float(input("Masukkan panjang diagonal1: "))
        diagonal2 = float(input("Masukkan panjang diagonal2: "))
        luas = luaslynglyng(diagonal1, diagonal2)
        print(f"Maka Luas Belah Ketupat: {luas}")
    else:
        print('Nomer Bgn Datar Gaada')

elif (kategori == 2):
    menubngrng()

    pilihan_bgn_rng = int(input('Pilihanmu : '))
        
    if pilihan_bgn_rng == 1:
        sisi = float(input("Masukkan panjang sisi: "))
        Volume = volumekubus(sisi)
        print(f"Maka Volume Kubus: {Volume}")
    elif pilihan_bgn_rng == 2:
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan panjang lebar: "))
        tinggi = float(input("Masukkan panjang tinggi: "))
        Volume = volumebalok(lebar, panjang,  tinggi)
        print(f"Maka Volume Balok: {Volume}")
    else:
        print('Nomer Bgn Ruang Gaada')

else:
    print('Nomer Kategori Gaada')