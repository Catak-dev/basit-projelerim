
tcno = input("litfen tc imlik numarasını girin: ")

uzunluk = len(tcno)
ilkrakam = tcno[0]

if uzunluk != 11:
    print("HATA: tc no 11 rakam olmalı ve sıfırla başlamamalı. Başvuru onaylanmadı")
else:

    ilkonrakam = tcno[:10]
    sonrakam = tcno[10]
    toplam = 0

    for rakam in ilkonrakam:
        toplam = toplam + int(rakam)

    toplam = str(toplam)

    if toplam[-1] == sonrakam:
        print("geçerli tc no")
    else:
        print("geçersiz tc no. başvuru onaylanmadı")

input("çıkmak için entera basın: ")