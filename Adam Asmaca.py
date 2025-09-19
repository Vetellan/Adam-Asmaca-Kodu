import random             #Rastgele kelime seçtirmek için

WORDS = [
    "Ahmet","Mehmet","Ali","Mustafa","Emre","Burak","Can","Umut","Efe","Serkan",
    "Yasin","Furkan","Kaan","Mert","Hakan","Baran","Kemal","Oğuz","Ömer","Recep",
    "Halil","Tolga","Onur","Deniz","Volkan","İsmail","Erhan","Cem","Levent","Fatih",
    "Ayşe","Fatma","Elif","Zeynep","Merve","Seda","Gamze","Hatice","Esra","Rabia",
    "Sevgi","Aylin","Melis","Buse","Yasemin","Derya","Hande","Selin","Nazlı","Ebru",
    "Gül","Özlem","Ceren","Betül","Hülya","Şeyma","İpek","Aslı","Tuğçe","Deniz",
    "Abdülhamit","Muhammed","İbrahim","Abdulkadir","Yıldıray","Necmettin","Abdurrahman","Nurettin","İskender","Kadircan",
    "Gülbahar","Perihan","Süreyya","Nergis","Şule","Gülistan","Hatun","Mihriban","Songül","Zehra",
    "Nursel","Neval","Gökçen","Nihan","Cemile","Gülay","Selver","Feride","Sevilay","Lütfiye"
]

gizli_kelime = random.choice(WORDS)   #Bu kod aralarından birini seçtiriyor.
kalan_can = 9                         #Oyuncunun canı bilemediği her tur azalacak.
tahmin = set()                        #Tekrar aynı harf girilirse, uyarı vermek adına set oluşturduk.
gorunen = ["_"] * len(gizli_kelime)   # _ _ _ _ Yapısı verebilmek için isim kadar altçizgi göstericez.

print(" ".join(gorunen))              # Altçizgiler ____ gibi görünmesin diye aralarına boşluk koyduk.

while kalan_can > 0:                  #Kalan can 0'a inene kadar oyun sürsün kodu.
    giris=input("Tahmininiz: ").strip().lower()  #Kullanıcıdan cevap alıcaz.
    if not giris:                 
        continue
    harf = giris[0]                        

    if harf in tahmin:
        print("Bu harfi zaten denedin!")
        continue
    tahmin.add(harf)                      #Bildiyse tahmin set'ine ekleme yapıyoruz.

    if harf in gizli_kelime.lower():         
        for i , c in enumerate(gizli_kelime):     #Burada indeks indeks arıyoruz
            if c.lower() == harf:
                gorunen[i] = c                    #Bulduğumuzda aynı indeksi harf ile değiştiriyoruz.
        print("Bildin!", " ".join(gorunen))
        if "_" not in gorunen:                    #Alt çizgi kalmadıysa oyunu bitir ve kazandın yaz.
            print("Oyunu kazandın!")
            break
    else: 
        kalan_can -=1                            #Ya da bilemezse canı -1 azalt.
        print("Bilemedin! Kalan Can: " , kalan_can)
        if kalan_can == 0:                       # Can 0 ise oyun bitti. 
            print(f"Oyun GG, Adam Asıldı. Kelime: {gizli_kelime}")
            break