import random
zloto = random.randint(0, 5)
czas = random.randint(0, 5)
zycie = random.randint(0, 5)
print(f"Czas: {czas}, Życie: {zycie}, Złoto: {zloto}")
if czas == 0 or zycie == 0 and zloto == 0:
    print("GAME OVER")

