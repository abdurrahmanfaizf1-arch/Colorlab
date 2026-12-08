from modul import colormix

def menu_utama():
    while True:
        print(f"{"="*45}\n{"COLORLAB: Palet Digital".center(45)}\n{"="*45}")
        print(" menu:")
        print(f"""1. Pencampuran Warna
2. Konversi format kode
3. Color Library
0. Keluar
        """)
        pilihan = int(input("Pilihan Menu:  "))
        if pilihan == 1:
            print("fitur pencampuran warna")
            colormix.colormix()
        elif pilihan == 2:
            print("fitur konversi kode warna")
        elif pilihan == 3:
            print("color library")
        elif pilihan == 0:
            print("keluar dari program\nterimakasih!")
            break
        else:
            print("Pilihan Tidak Tersedia!")

menu_utama()
print("="*45)