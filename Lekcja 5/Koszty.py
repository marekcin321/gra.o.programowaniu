Koszty = [34,52,12,34,22]
wynik = Koszty[0] + Koszty[1] + Koszty[2] + Koszty[3] + Koszty[4]
print(f"Suma Kostów wynosi: {Koszty}")
print(f"Ilość Kostów wynosi: {len(Koszty)}")
print(min(Koszty))
print(max(Koszty))
zmienna = 0
for suma in Koszty:  
    zmienna+=suma
print(zmienna)
for Koszt in Koszty:
    print(f"koszt wynosi: {Koszt}")