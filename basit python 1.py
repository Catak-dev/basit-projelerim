yaş_bilgisi = int(input("lütfen yaşınızı giriniz: "))
gazi_şehit_durumu = input("gazi veya şehit yakını iseniz evet değilseniz rastgele bir tuşa basın yazınız: ")
eğitim_durumu = input("öğrenci iseniz evet değilseniz rastgele bir tuşa basın basınız: ")
belediye_durumu = input("belediyede çalışıyorsanız evet çalışmıyorsanız rastgele bir tuşa basın basınız: ")

bilet_ücreti = 20

if yaş_bilgisi >= 65 or gazi_şehit_durumu == "evet":
    bilet_ücreti = bilet_ücreti * 0

if bilet_ücreti == 0:
    print("bilet ücretiniz yok")


else:

    if eğitim_durumu == "evet":
        bilet_ücreti = bilet_ücreti * 0.8

    if belediye_durumu == "evet":
        bilet_ücreti = bilet_ücreti * 0.8



    if belediye_durumu == "evet" and yaş_bilgisi < 18:
        print("başvurunuz onaylanmadı")
    elif eğitim_durumu == "evet" and belediye_durumu == "evet":
        print("başvurunuz onaylanmadı")
    else:
        print("bir bilet paranız: " , bilet_ücreti)
input("çıkmak içinrastgele bir tuşa basın: ")