from datetime import datetime

# berfungsi sebagai input nama siswa (tipe data string)
nama = input("Masukkan nama                       : ")
# berfungsi untuk menampilkan nama dan tipe datanya
print("Nama                       :", nama, "type =", type(nama))

# berfungsi sebagai input tempat lahir siswa (tipe data string)
tempat = input("Masukkan tempat lahir               : ")
# berfungsi untuk menampilkan tempat lahir dan tipe datanya
print("Tempat Lahir               :", tempat, "type =", type(tempat))

# berfungsi sebagai input tanggal lahir siswa dalam format string
# lalu mengubahnya menjadi tipe data date
tanggal_lahir = datetime.strptime(
    input("Masukkan tanggal lahir (dd-mm-yyyy) : "),
    "%d-%m-%Y"  # berfungsi sebagai format hari-bulan-tahun
).date()        # berfungsi untuk mengambil tanggal saja (date)

# berfungsi untuk menampilkan tanggal lahir dengan format dd-mm-yyyy
# tanpa mengubah tipe data date
print(
    "Tanggal Lahir              :",
    tanggal_lahir.strftime("%d-%m-%Y"),
    "type =",
    type(tanggal_lahir)
)

# berfungsi sebagai input alamat siswa (tipe data string)
alamat = input("Masukkan alamat                     : ")
# berfungsi untuk menampilkan alamat dan tipe datanya
print("Alamat                     :", alamat, "type =", type(alamat))

# berfungsi sebagai input asal sekolah siswa (tipe data string)
asal_sekolah = input("Masukkan asal sekolah               : ")
# berfungsi untuk menampilkan asal sekolah dan tipe datanya
print("Asal Sekolah               :", asal_sekolah, "type =", type(asal_sekolah))

# berfungsi sebagai input jarak rumah ke sekolah (tipe data float)
jarak_rumah = float(input("Masukkan jarak rumah ke sekolah (KM): "))
# berfungsi untuk menampilkan jarak rumah dan tipe datanya
print("Jarak Rumah Ke Sekolah     :", jarak_rumah, "type =", type(jarak_rumah))

# berfungsi sebagai input pekerjaan ayah (tipe data string)
pekerjaan_ayah = input("Masukkan pekerjaan ayah             : ")
# berfungsi untuk menampilkan pekerjaan ayah dan tipe datanya
print("Pekerjaan Ayah             :", pekerjaan_ayah, "type =", type(pekerjaan_ayah))

# berfungsi sebagai input gaji ayah (tipe data integer)
gaji_ayah = int(input("Masukkan gaji ayah                  : "))
# berfungsi untuk menampilkan gaji ayah dan tipe datanya
print("Gaji Ayah                  :", gaji_ayah, "type =", type(gaji_ayah))

# berfungsi sebagai input pekerjaan ibu (tipe data string)
pekerjaan_ibu = input("Masukkan pekerjaan ibu              : ")
# berfungsi untuk menampilkan pekerjaan ibu dan tipe datanya
print("Pekerjaan Ibu              :", pekerjaan_ibu, "type =", type(pekerjaan_ibu))

# berfungsi sebagai input gaji ibu (tipe data integer)
gaji_ibu = int(input("Masukkan gaji ibu                   : "))
# berfungsi untuk menampilkan gaji ibu dan tipe datanya
print("Gaji Ibu                   :", gaji_ibu, "type =", type(gaji_ibu))
