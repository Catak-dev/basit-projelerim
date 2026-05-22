sözlü_sonuçları = []

sayac = 1
toplam = 0
ortalama = 0

while sayac <= 10:
    notunuz = int(input("lütfen " +str(sayac)+". sınav notunuzu girin: "))

    sözlü_sonuçları.append(notunuz)
    toplam = toplam + notunuz
    sayac += 1

sözlü_sonuçları.sort()
print("en düşük notunuz: ",sözlü_sonuçları[0])
print("en yüksek notunuz: ",sözlü_sonuçları[-1])

ortalama = int(toplam / (sayac - 1))

print("sözlü ortalamanız: ",ortalama)
input("çıkmak için entera basın: ")