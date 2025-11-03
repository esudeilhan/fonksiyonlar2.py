
def topla( sayi1 ,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc
def cikar( sayi1 ,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc
def carp( sayi1 ,sayi2):
    global sonuc
    sonuc=sayi1**sayi2
    return sonuc
def böl( sayi1 ,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc

sayi1=float(input("sayı 1"))
sayi2=float(input("sayı 2"))



print("""  İŞLEM MENÜSÜ
          1-TOPLAMA
          2-ÇIKARMA
          3-ÇARP
          4-BÖL   """)

islem=int(input("islemi giriniz"))
if islem==1:
    topla(sayi1,sayi2)
elif islem==2:
    cikar(sayi1,sayi2)
elif islem ==3:
    carp(sayi1,sayi2)
else:
    böl(sayi1,sayi2)
print(sonuc)