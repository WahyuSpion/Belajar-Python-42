# data yang dimasukkan pasti string 
data = input("masukkan data:")

print("data = ",data, ",type =",type(data))

#jika kita ingin mengambil float,maka
angka_float = float(input("masukkan angka: "))
print("data = " ,angka_float,type(angka_float))

#jika kita ingin mengambil integer,maka
angka = int(input("masukkan angka:"))
print("data = ",angka,type(angka))

#bagaimana dengan boolean
biner = bool(int(input("masukkan nilai boolean: ")))

print("data = ","biner",type =(biner))