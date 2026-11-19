rok = 2026
roku = input("Podaj swój rok urodzenia: ")
try:
    roku=int(roku)
    wiek = rok - roku
    print(f"Mam {wiek} lat")
    print(f"Urodziłem się w {roku} roku")
except:
    print("Podana wartosc to nie liczba!")
        
    
