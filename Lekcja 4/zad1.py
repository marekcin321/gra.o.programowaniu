lista3= ["diamentowy miecz", "diamentowy kilof", "AK-47"]
print("cześć tu sklep")
try:
    x = int(input("Wpisz index przedmiotu: ")) 
    print(f"Twój przedmiot to: {lista3[x-1]}")
except:
    print("Podana wartosc jest nieprawidłowa. Podaj numer od 1 do 3")
    
