# latihan logika dan komparasi 
# membuat gabungan area rentang dari angka 
# ++++3----------10+++++

inputUser = float(input('masukkan angka antara 3-10 = '))

# ++++++}-------------
# memeriksa angka kurang dari 3
isiKurangDari = (inputUser <3)
print("kurng dari 3 =",isiKurangDari)

# -------------10+++++++

isiLebihDari = (inputUser > 10)
print("lebih dari 10 =",isiLebihDari)

# ++++++}-------------10+++++++

isCorrect = isiKurangDari or isiLebihDari
print("angka yang anda masukkan: ",isCorrect)


# --------}+++++++++++10----------
# kasus irisan 
print("\n",10*'=','IRISAN',10*'=')
inputUser = float(input("masukkan angka yang benilai\nlebih dari 3 \ndan kurang dari 10\n:"))

# ---------}++++++++++++++
# lebih dari 3
isiLebihDari = inputUser > 3
print("lebih dari 3 =",isiLebihDari)

# ++++++++++10----------
# kurang dari 10 
isiKurangDari = inputUser < 10 
print("kurang dari 10 = ",isiKurangDari)

# ---------}++++++++++++++10----------
isCorrect = isiLebihDari and isiKurangDari
print("angka yang anda masukkan: ",isCorrect)