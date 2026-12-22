import random

# # MISJA 1: Twoje pierwsze zaklęcie

# # Napisz program, który wyświetli 3 linijki:
# # - "Witaj w Krainie Kodu!"
# # - Twoje imię
# # - nazwę gry, którą chcesz zrobić

# print("Witaj w Krainie Kodu!")
# print("Dawid")
# print("Gra Lodowy Smok")

# # Napisz program, który:
# # 1. Pyta o imię bohatera (input)
# # 2. Pyta o supermoc bohatera
# # 3. Pyta o wroga bohatera
# # 4. Wyświetla zdanie:
# #    "Bohater [imię] ma moc [supermoce] i walczy z [wróg]!"

# imie_bohatera = input('Jak ma na imię Twój bohater?')
# supermoc_bohatera = input('Jaką ma supermoc?')
# wrog_bohatera = input('Kto jest jego wrogiem?')
# print(f'Bohater {imie_bohatera} ma moc {supermoc_bohatera} i walczy z {wrog_bohatera}!')

# # MISJA 3: Konsola, która ucieka

# input("Naciśnij Enter, aby zakończyć...")

# # MISJA 4: Twoja pierwsza historia (Mad Libs)

# # Moja pierwsza historia
# zwierze = input('Podaj zwierze: ')
# kolor = input('Podaj kolor: ')
# miejsce = input('Podaj miejsce: ')
# czynnosc = input('Podaj czynnosc: ')
# liczba = input('Podaj liczbe: ')

# print(f'Pewnego dnia {zwierze} w kolorze {kolor} poszło do {miejsce}, żeby {czynnosc} aż {liczba} razy!')

# # WYZWANIE DODATKOWE: Tajne imię
# for i in range(3):
#     print(imie_bohatera)

# # LEKCJA 2 — SKARBIEC BOHATERA
    
# # MISJA 1: Karta bohatera
    
# imie = imie_bohatera
# zycie = 100
# sila = 25
# poziom = 1

# print(f'Bohater: {imie}, Życie: {zycie}, Siła: {sila}, Poziom: {poziom}')
# type(imie)
# type(zycie)

# # MISJA 2: Awans na wyższy poziom

# poziom += 1
# sila += 10
# zycie += 50

# print(f'Awans! Nowy poziom: {poziom}')
# print(f'Nowa siła: {sila}')
# print(f'Nowa siła: {zycie}')

# # MISJA 3: Pytamy gracza

# rok_urodzenia = int(input('Podaj rok urodzenia bohatera: '))
# wiek = 2026 - rok_urodzenia
# print(f'Twój bohater ma {wiek} lat!')

# # MISJA 4: Generator postaci z AI

# imieAI = input("Jak masz na imię? ")
# klasaAI = input("Jaka jest klasa twojej postaci? ")
# bronAI = input("Jaka jest twoja ulubiona broń? ")

# print(f"Twoja postać to {imieAI}, jej klasa to {klasaAI}, a ulubiona broń to {bronAI}!")

# # WYZWANIE: Kalkulator skarbca

# # Napisz program, który pyta o:
# # - ile złota ma bohater
# # - ile złota znalazł w skrzyni
# # - ile złota wydał w sklepie

# # A potem oblicza i wyświetla, ile mu zostało.
# zloto = int(input('Ile zlota ma bohater? '))
# znalazl = int(input('Ile zlota znalazl bohater w skrzyni? '))
# wydal = int(input('Ile zlota bohater wydal w sklepie? '))
# zostalo = zloto + znalazl - wydal
# print(f'Bohater ma {zostalo} zlota')

# # LEKCJA 3 — MISTRZ MATEMATYKI

# # MISJA 1: Połowa życia
# max_zycie = 150
# obecne_zycie = 75
# brakuje = max_zycie - obecne_zycie
# leczy = brakuje / 2
# nowe_zycie = obecne_zycie + leczy

# print(f'Mikstura uleczyla {leczy} zycia')
# print(f'Bohater ma teraz {zycie} zycia')
# print(f'Nowe zycie ma typ: {type(nowe_zycie)}')

# # MISJA 2: Prędkość bohatera
# dystans = float(input('Dystans jaki przebiegl bohater? '))
# czas = float(input('Ile godzin biegl? '))
# szybkosc = dystans/czas
# print(f'Bohater biegł z prędkością {szybkosc} km/h')

# # MISJA 3: Przeliczanie jednostek

# ms = float(input("Podaj m/s: "))
# kmh = ms * 3.6
# print(f"Bochater Poruszał się z prędkością {kmh} km/h")
# print(f"Bochater Poruszał się z prędkością {round(kmh,2)} km/h")

# miecz = 49.99
# tarcza = 129.50
# koszt = 3*miecz + 2*tarcza
# zloty = float(input("Ile masz złota: "))
# if zloty >= koszt:
#     print(f"Do Zaplaty: {koszt}")
#     print(f"Masz: {zloty}")
#     print(f"Zostało ci: {round(zloty - koszt,2)} zlotych")
# else:
#     print(f"Nie stać cię! Brakuje ci {round(koszt - zloty,2)} zlotych")

# liczba = random.uniform(5.0,15.0)
# print(f"Dostałeś {round(liczba,1)} punktów obrażeń")

# plecak = ["miecz", "tarcza", "mikstura", "mapa", "łuk"]
# print(f'pierwszy przedmiot to {plecak[0]}')
# print(f'a ostatni to {plecak[4]}')
# print(f"A cały plecak to {plecak}")

# plecak.append("Sztabka złota")
# plecak.append("Rachunek")
# plecak.remove(plecak[2])
# print(f"teraz caly plecak to {plecak}")
# print(f"liczba przedmiotów to: {len(plecak)}")
# indeks = random.randint(0, len(plecak) - 1)
# print(f"Bohater wyciąga: {plecak[indeks]}")
# dodac = input("Jaki Przedmiot włożyć do plecaka: ")
# plecak.append(dodac)
# i = int(input("Podaj numer przedmiotu do podmiany: "))
# usu = input("Podaj nazwę przedmiotu do zmiany: ")
# plecak[i] = usu
# usun = input("Jaki przedmiot usunąć: ")
# plecak.remove(usun)
# print(f"Całość to: {plecak}")
# print(f"Długość to: {len(plecak)}")
# ceny = [50,120,15,35,1,60]
# for i in range(len(plecak)):
#     print(f"{plecak[i]} - {ceny[i]}")
# wszystko = sum(ceny)
# print(f"Łączna wartość plecaka to: {wszystko}")
# rzeczy = [10,25,43,65,12]
# print(f"Miecz - {rzeczy[1-1]}")
# print(f"Łopata - {rzeczy[2-1]}")
# print(f"Kilof - {rzeczy[3-1]}")
# print(f"Łuk - {rzeczy[4-1]}")
# print(f"Granat - {rzeczy[5-1]}")
# ii = int(input("Wybierz przdmiot od 1 do 5: "))
# iii = int(input("Ile masz złota: "))
# if rzeczy[ii-1] <= iii:
#     print("Stać cię!")
# else:
#     print("Nie Stać cię!")
# kolory = ["Czerwony","Zielony","Niebieski","Żółty"]
# a=1
# for i in kolory: 
#     print(f"{i} - {a}")
#     a += 1
# print(len(kolory))
# koszty = [50, 120, 30, 200]
# print(f"Koszty - {koszty}")
# print(f"Największy koszt to: {max(koszty)}")
# print(f"Najmniejszy koszt to: {min(koszty)}")
# print(f"Koszty Razem to: {sum(koszty)}")
# for i in kolory:
#     print(i)
# for i in koszty:
#     print(f"Koszt: {i}")
# b=0
# for i in koszty:
#     b += i
# print(b)
# c=0
# d=1
# for i in koszty:
#     c += i
#     print(f"Po {d} kosztach: {c}")
#     d += 1
# todo = ["Zjeść Śniadanie","Pójść do szkoly","Wrócić ze szkoły"]
# status = []
# for tod in todo:
#     pyt = input(f"Czy {tod} zostało wykonane: ")
#     status.append(pyt)
# for i in range(len(todo)):
#     print(f"{todo[i]} - {status[i]}")
# print(*range(6))
# print(*range(3,7))
# print(*range(3,89,7))
# for i in range(1,21):
#     if i % 2 == 0:
#         print(i)
#         i += 1
# oceny = [4,5,3,2,6]
# e = 0
# for i in oceny:
#     i /= len(oceny)
#     e += i
# print(f"Średnia ocen to: {e}")
# szybkosc = int(input("Podaj prędkość: "))
# if szybkosc > 100:
#     print("Jedziesz Za Szybko!")
# elif szybkosc < 30:
#     print("Jedziesz Za Wolno!")
# ustaw = input("Podaj hasło które chesz ustawić: ")
# haslo = input("Podaj hasło: ")
# if haslo == ustaw:
#     print("Witaj w grze!")
# else:
#     print("Złe hasło!")
# temperatura = int(input("Podaj Temperature: "))
# if temperatura < 0:
#     print("Mróz!")
# elif temperatura >= 0 and temperatura <= 15:
#     print("chłodno!")
# elif temperatura >= 16 and temperatura <= 25:
#     print("Przejemnie!")
# elif temperatura > 25:
#     print("Gorąco!")
# aaa = int(input("Ile masz lat: "))
# try:
#     aaa=int(aaa)
#     if aaa >= 18:
#         print("Dorosły")
#     elif aaa >= 13 and aaa < 18:
#         print("Nastolatek")
#     else:
#         print("Dziecko")
# except:
#     print("Podana wartosc to nie liczba!")
# pun = int(input("Ile masz punktów: "))
# try:
#     pun=int(pun)
#     if pun >= 90:
#         print("Ocena: 5")
#     elif pun >= 75 and pun < 90:
#         print("Ocena: 4")
#     elif pun >= 50 and pun < 75:
#         print("Ocena: 3")
#     else:
#         print("Ocena: 2")
# except:
#     print("Podana wartosc to nie liczba!")

przedmioty = [("miecz", 50), ("tarcza", 120), ("mikstura", 15), ("mapa", 5)]
for j,i in przedmioty: # j oraz i w tym przypadku są odnisieniami bezpośrednio do 1 i 2 wartości w nawiasach
    if i > 100:
        print(f"{j} Cenny")
    elif i >= 20 and i <= 100:
        print(f"{j} średni")
    elif i < 20:
        print(f"{j} Tani")
ocen= [5, 3, 2, 4, 5, 1, 4]
dobre = 0
dostateczne = 0
złe = 0
for i in ocen:
    if i >= 4:
        dobre += 1
    elif i == 3:
        dostateczne += 1
    elif i < 3:
        złe += 1
print(dobre)
print(dostateczne)
print(złe)
zycie = 100
for i in range(5):
    obr = random.randint(10,31)
    zycie -= obr
    print(f"Tura:{i+1} zabrano {obr} życia zostało {zycie} życia")
    if zycie <= 0:
        break
if zycie > 0:
        print("przetrwałeś")
else:
    print("Game Over!")
       