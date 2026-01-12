# Program ini digunakan untuk menampilkan data diri
# Setiap data akan ditampilkan beserta tipe datanya

# =========================
# Deklarasi variabel data
# =========================

nama = "Pak Asen"                 # Menyimpan nama (tipe data string)
tempat = "Sidoarjo"               # Menyimpan tempat lahir (string)
tanggal_lahir = "2008, 05, 28"    # Menyimpan tanggal lahir (string)
alamat = "Jl. Jalak Bali No. 10"  # Menyimpan alamat rumah (string)
asal_sekolah = "SMK ANTARTIKA 1 SDA"  # Menyimpan asal sekolah (string)
jarak_rumah = "5 km"              # Menyimpan jarak rumah ke sekolah (string)
pekerjaan_ayah = "buruh pabrik"   # Menyimpan pekerjaan ayah (string)
gaji_ayah = 10000000              # Menyimpan gaji ayah (integer)
pekerjaan_ibu = "Ibu Rumah Tangga" # Menyimpan pekerjaan ibu (string)
gaji_ibu = 500000                 # Menyimpan gaji ibu (integer)

# Mengatur lebar tampilan agar output rapi
lebar = 25

# =========================
# Menampilkan judul
# =========================

print("TUGAS:")
print("Buat tampilan sebagai berikut dengan menggunakan python\n")

# =========================
# Menampilkan data dan tipe data
# =========================

print(f"{'Nama'.ljust(lebar)} : {nama}, type = {type(nama)}")
print(f"{'Tempat'.ljust(lebar)} : {tempat}, type = {type(tempat)}")
print(f"{'Tanggal Lahir'.ljust(lebar)} : {tanggal_lahir}, type = {type(tanggal_lahir)}")
print(f"{'Alamat'.ljust(lebar)} : {alamat}, type = {type(alamat)}")
print(f"{'Asal Sekolah'.ljust(lebar)} : {asal_sekolah}, type = {type(asal_sekolah)}")
print(f"{'Jarak Rumah ke Sekolah'.ljust(lebar)} : {jarak_rumah}, type = {type(jarak_rumah)}")
print(f"{'Pekerjaan Ayah'.ljust(lebar)} : {pekerjaan_ayah}, type = {type(pekerjaan_ayah)}")
print(f"{'Gaji Orang Ayah'.ljust(lebar)} : {gaji_ayah}, type = {type(gaji_ayah)}")
print(f"{'Pekerjaan Ibu'.ljust(lebar)} : {pekerjaan_ibu}, type = {type(pekerjaan_ibu)}")
print(f"{'Gaji Ibu'.ljust(lebar)} : {gaji_ibu}, type = {type(gaji_ibu)}")
