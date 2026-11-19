try:
    matematyka = float(input('Podaj Swoją ocene z Matematyki: '))
    polski = float(input('Podaj Swoją ocene z Polskiego: '))
    angielski = float(input('Podaj Swoją ocene z angielskiego: '))
    średnia = (matematyka + polski + angielski) / 3
    print(f"Twoja Średnia to: {średnia}, {type(średnia)}")
    
except:
    print("Podana wartosc jest błędna.")

