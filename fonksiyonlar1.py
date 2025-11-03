def deneme(yazi):
    print(yazi)
#isim=input("isminizi giriniz")
#deneme(isim)
def usbul(taban,us):
    global sonuc
    sonuc=taban**us
    return sonuc

taban=int(input("taban değerini giriniz"))
us=int(input("üs değerini giriniz"))
usbul(taban,us)
print(f"{taban} nın {us} ıncı kuvveti {sonuc} dir")
print(pow(2,3))