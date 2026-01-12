data = "ini adalah string"
print(data)
print(type(data))

# 1. cara membuat string

'''

    1. dengan menggunakan single quote
    2. dengan menggunakan double qoute 
    

'''

data = "Menggunakan single quote"
print(data)

data = "Menggunakan double quote"
print(data)

print('"Halo, apa kabar?"')
print("'Halo, apa kabar?'")
print("ini adalah hari jumat")

# 2. menggunakan tanda \
# membuat tanda ' menjadi string
print('mari sholat jum\at')
print('g\'day, isn\'t it?')

# backlash
print("C:\\user\\Ucup")

# tab
print("ucup \botong, jadi deketan")

# newline
print("baris pertama,\nbaris kedua,") # LF -> line feed  -> unix, macos, linux
print("baris pertama,\rbaris kedua,") # CR -> carriage return -> commodore, acorn, lisp
print("baris pertama,\r\baris kedua,") # CRLF -> line feed carriage return -> dipakai oleh windows

# 3. string literal atau raw

# hati hati 
print('C:\new folder') # akan salah path nya

# menggunakan raw string
print(r'c:\new folder')

# multiline literal string
print("""
Nama : Ucup
Kelas : 3 SD
""")

# multiline literal string dan raw
print("""
Nama : Ucup
Kelas : 3 SD\new normal
Website : www.ucup.com/newID
""")
