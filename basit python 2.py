import random

pcsayi = random.randint(1,100)
tahminim = 0

while tahminim != pcsayi:
    tahminim = int(input("lütfen bir sayı girin: "))

    if tahminim > pcsayi:
        print("tutulan sayı daha küçük")

    if tahminim < pcsayi:
        print("tututulan sayı daha büyük")

    if tahminim == pcsayi:
        print("sayıyı buldunuz")

input("çıkmak için entere basın: ")