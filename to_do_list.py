tasks = []

while True:
    print("--- MY TO-DO LIST ---")

    pilih = input("Apa yang kamu akan lakukan ? (tambah, lihat, hapus, keluar): ")

    if pilih == "tambah":
        tugas = input("Masukkan tugas: ")
        tasks.append(tugas)
        print("Tugas ditambahkan")
        print()
        
    elif pilih == "lihat":
        if tasks == []:
            print("Belum ada tugas")
        else:
            i = 1
            for task in tasks:
                print(i, task)
                i += 1
        print()

    elif pilih == "hapus":
        print("Daftar Tugas:")
        i = 1
        for task in tasks:
            print(i, task)
            i += 1

        hapus = int(input("Nomor tugas yang dihapus: "))
        tasks.pop(hapus - 1)
        print("Tugas dihapus")
        print()

    elif pilih == "keluar":
        print("Sampai jumpa!")
        break
    
    else:
        print("Perintah tidak dikenal.")
