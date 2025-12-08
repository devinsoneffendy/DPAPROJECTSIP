def menu_utama():
    print("\n===============================")
    print(" PROGRAM PENGELOLAAN BARANG")
    print("===============================")
    print("1. Pengolahan Data Barang")
    print("2. Lihat Data Barang")
    print("3. Kasir")
    print("4. History Transaksi")
    print("0. Keluar")

def menu_pengolahan():
    print("\n=== PENGOLAHAN DATA BARANG ===")
    print("1. Tambah Barang")
    print("2. Hapus Barang")
    print("3. Edit Barang")
    print("0. Kembali")

def rupiah(angka):
    return "Rp{:,.0f}".format(angka).replace(",", ".")

def baca_barang():
    data = []
    try: #Dibantuin copilot
        file = open("barang.txt", "r")
        for line in file:
            data.append(line.strip().split(","))
        file.close()
    except:
        pass
    return data

def edit_barang():
    kode = input("Kode barang yang ingin diedit : ")
    data = baca_barang()
    for d in data:
        if d[0] == kode:
            print("1. Edit Nama")
            print("2. Edit Quantity")
            print("3. Edit Harga")
            pilih = input("Pilih : ")
            if pilih == "1":
                d[1] = input("Nama baru : ")
            elif pilih == "2":
                d[2] = input("Qty baru : ")
            elif pilih == "3":
                d[3] = input("Harga baru : ")
            simpan_barang(data)
            print("Data barang berhasil diedit.")
            return
    print("Barang tidak ditemukan.")


