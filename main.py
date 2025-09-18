"""
Disuruh membuat sistem pendaftaran kursus melalui 2 tahap:
- Pendaftaran kursus
- Tampilan status pendaftaran

dengan aturan:
- pengguna dapat mendaftar kursus ✅
- kursus ada batas kuota dan jadwal ✅
- jika kursus penuh, ditolak ✅
- jika ditolak, keluarkan alasan ✅
- jika diterima, keluarkan keterima ✅
- ada maksimum kursus (3) ✅
"""

print("="*50)
print("FESMARO ACADEMY".center(50))
print("="*50)

# Data kursus
# Datascience Course
kuotaDS = 3
isRegisDS = False

# Competitive programming course
kuotaCP = 5
isRegisCP = False

# Fullstack web course
kuotaFS = 2
isRegisFS = False

# Machine learning course
kuotaML = 0
isRegisML = False

# UI/UX Course
kuotaUIUX = 1
isRegisUIUX = False

# Input nama dan output list kursus
nama = input("Masukan nama: ")
print(f"Selamat datang, {nama.capitalize()}! Silahkan pilih kursus: ")
print(f"1. Data science course             (06-09-2025) (Tersedia {kuotaDS} kuota)")
print(f"2. Competitive programming course (10-09-2025) (Tersedia {kuotaCP} kuota)")
print(f"3. Fullstack web course           (06-09-2025) (Tersedia {kuotaFS} kuota)")
print(f"4. Machine learning course        (02-09-2025) (Tersedia {kuotaML} kuota)")
print(f"5. UI/UX Course                   (08-09-2025) (Tersedia {kuotaUIUX} kuota)")

# untuk membatasi kursus
max = 3

# untuk check point kursus
i = 0

# Selama check point tidak lebih sama dengan max
while i < max:
    pilih = int(input("\nMasukkan kursus yang dipilih (1-5): "))

    if pilih == 1:
        # jika sudah terdaftar
        if isRegisDS:
            print("Ditolak! Anda sudah terdaftar")
        # jika kuota habis
        elif kuotaDS <= 0:
            print("Ditolak! Kuota kursus tidak tersedia")
        # jika jadwal bentrok dengan jadwal kursus lain
        elif isRegisFS:
            print("Ditolak! Bentrok dengan jadwal Fullstack course")
        # jika tidak semuanya, maka diterima
        else:
            isRegisDS = True
            kuotaDS -= 1
            i += 1
            print("Diterima! Anda telah terdaftar di kursus ini")
    elif pilih == 2:
        # jika sudah terdaftar
        if isRegisCP:
            print("Ditolak! Anda sudah terdaftar")
        # jika kuota habis
        elif kuotaCP <= 0:
            print("Ditolak! Kuota kursus tidak tersedia")
        # jika tidak semuanya, maka diterima
        else:
            isRegisCP = True
            kuotaCP -= 1
            i += 1
            print("Diterima! Anda telah terdaftar di kursus ini")
    elif pilih == 3:
        # jika sudah terdaftar
        if isRegisFS:
            print("Ditolak! Anda sudah terdaftar")
        # jika kuota habis
        elif kuotaFS <= 0:
            print("Ditolak! Kuota kursus tidak tersedia")
        # jika jadwal bentrok dengan jadwal kursus lain
        elif isRegisDS:
            print("Ditolak! Jadwal bentrok dengan Data science course")
        # jika tidak semuanya, maka diterima
        else:
            isRegisFS = True
            kuotaFS -= 1
            i += 1
            print("Diterima! Anda telah terdaftar di kursus ini")
    elif pilih == 4:
        # jika sudah terdaftar
        if isRegisML:
            print("Ditolak! Anda sudah terdaftar")
        # jika kuota habis
        elif kuotaML <= 0:
            print("Ditolak! Kuota kursus tidak tersedia")
        # jika tidak semuanya, maka diterima
        else:
            isRegisML = True
            kuotaML -= 1
            i += 1
            print("Diterima! Anda telah terdaftar di kursus ini")
    elif pilih == 5:
        # jika sudah terdaftar
        if isRegisUIUX:
            print("Ditolak! Anda sudah terdaftar")
        # jika kuota habis
        elif kuotaUIUX <= 0:
            print("Ditolak! Kuota kursus tidak tersedia")
        # jika tidak semuanya, maka diterima
        else:
            isRegisUIUX = True
            kuotaUIUX -= 1
            i += 1
            print("Diterima! Anda telah terdaftar di kursus ini")
    # Jika yang diinput bukan antara 1 dan 5
    else:
        print("Hanya menerima masukan (1-5)!")
    
    # berfungsi sebagai penentuan apakah memilih kursus selanjutnya
    if i < max:
        check = input("Mau daftar kursus lain (y/n): ")
        # jika diinput n atau N maka keluar dari while 
        if check.upper() == 'N':
            break
        # jika selain N, maka lanjut
        else:
            continue

# STATUS PENDAFTARAN
print("\n" + "="*50)
print("Status Pendaftaran".center(50))
print("="*50)
print(f"Nama: {nama.capitalize()}")
print("Kursus yang dipilih: ")

# Perulangan untuk menampilkan kursus yang dipilih
for j in range(1, 6):
    if j==1 and isRegisDS:
        print("- Data science course              (06-09-2025)")
    elif j==2 and isRegisCP:
        print("- Competitive programming course  (10-09-2025)")
    elif j==3 and isRegisFS:
        print("- Fullstack web course            (06-09-2025)")
    elif j==4 and isRegisML:
        print("- Machine learning course         (02-09-2025)")
    elif j==5 and isRegisUIUX:
        print("- UI/UX course                    (08-09-2025)")

print("\nKursus yang masih tersedia: ")
# Perulangan untuk kursus yang masih tersedia WALAUPUN bentrok jadwalnya
for j in range(1, 6):
    if j==1 and not isRegisDS and kuotaDS > 0:
        print("- Data science course              (06-09-2025)")
    elif j==2 and not isRegisCP and kuotaCP > 0:
        print("- Competitive programming course  (10-09-2025)")
    elif j==3 and not isRegisFS and kuotaFS > 0:
        print("- Fullstack web course            (06-09-2025)")
    elif j==4 and not isRegisML and kuotaML > 0:
        print("- Machine learning course         (02-09-2025)")
    elif j==5 and not isRegisUIUX and kuotaUIUX > 0:
        print("- UI/UX course                    (08-09-2025)")
