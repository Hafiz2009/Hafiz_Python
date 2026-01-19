# Program Kalkulator Sederhana
# Program ini digunakan untuk melakukan operasi matematika dasar

while True:  
    # Menampilkan judul program
    print("Kalkulator Sederhana")
    print("==============================")

    # Meminta input angka pertama dan mengubahnya ke tipe integer
    angka1 = int(input("Masukkan angka 1 : "))

    # Meminta input angka kedua dan mengubahnya ke tipe integer
    angka2 = int(input("Masukkan angka 2 : "))

    # Meminta input operator dari user
    operator = input("Masukkan Operator (+, -, *, /) : ")

    # Percabangan untuk menentukan operasi yang digunakan
    if operator == "+":
        hasil = angka1 + angka2          # Penjumlahan
    elif operator == "-":
        hasil = angka1 - angka2          # Pengurangan
    elif operator == "*":
        hasil = angka1 * angka2          # Perkalian
    elif operator == "/":
        hasil = angka1 / angka2          # Pembagian
    else:
        print("Operator tidak valid!")   # Jika operator salah
        continue

    # Menampilkan hasil perhitungan
    print("Hasilnya =", hasil)

    # Menanyakan apakah user ingin melanjutkan
    lanjut = input("Apakah anda ingin melanjutkan lagi? (Y/N) : ")

    # Jika user memilih N maka program berhenti
    if lanjut.lower() == "n":
        print("Terima Kasih")
        break                            # Keluar dari perulangan
