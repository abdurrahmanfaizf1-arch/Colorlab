def colormix():
  #HEADER
  print(f"{"-"*45}")
  print(f"{"PENCAMPURAN WARNA".center(45)}")
  print(f"{"-"*45}")

  #BODY
  print("Masukkan 2 Warna (HEX)")
  warna1 = input("masukkan kode hex:  #")
  warna2 = input("masukkan kode hex:  #")

    #KONVERSI HEX to RGB
  r1 = int(warna1[0:2], 16)
  g1 = int(warna1[2:4], 16)
  b1 = int(warna1[4:6], 16)
  r2 = int(warna2[0:2], 16)
  g2 = int(warna2[2:4], 16)
  b2 = int(warna2[4:6], 16)

    #PENCAMPURAN
  newr= round((r1+r2)/2)
  newg= round((g1+g2)/2)
  newb= round((b1+b2)/2)
  NEWRGB =(newr, newb, newg)

    #KONVERSI RGB to HEX
  hexr = format(newr, "02X")
  hexg = format(newg, "02X")
  hexb = format(newb, "02X")
  hasil = f"#{hexr}{hexg}{hexb}"
  print(hasil)