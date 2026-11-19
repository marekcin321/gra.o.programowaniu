saldo = 1000
password = "2137"
print("Witam w Bankomacie Proszę podać Pin")
for i in range(3):
    EnterPin=input()
    if EnterPin == password:
        print("poprawny Pin")
        break
    else:
        print("nie poprawny Pin")
        if i == 2:
            print("Karta Zablokowana...")
        continue
print("Jaką kowtę chcesz wypłacić ???")
