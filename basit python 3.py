ozel_karakter = "!.,*/"
buyuk_harf = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
kuçuk_harf = "abcçdefgğhii̇jklmnoöprsştuüvyz"
rakam = "0123456789"

bhsayi = 0
khsayi = 0
oksayi = 0
rksayi = 0

girilen_sifre = input("lütfen bir şifre girin: ")

for harf in girilen_sifre:
    if harf in buyuk_harf:
        bhsayi += 1
    if harf in kuçuk_harf:
        khsayi += 1
    if harf in rakam:
        rksayi += 1
    if harf in ozel_karakter:
        oksayi += 1

if bhsayi > 0 and khsayi > 0 and rksayi > 0 and oksayi > 0:
    print("Şifre onaylandı. Şifreniz: ",girilen_sifre)
else:
    print("Şifrede en az bir büyük harf bir küçük harf bir rakam ve bir özel karakter olmalıdır")
input("çıkmak için entera basın: ")