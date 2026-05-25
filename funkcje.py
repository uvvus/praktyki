def dodaj_towar(magazyn):
  nazwa = input("Podaj nazwę towaru: ")
  if nazwa in magazyn:
    print(f"Produkt '{nazwa}' już istnieje w magazynie.")
    return
  ilosc = int(input("Podaj ilość: "))
  magazyn[nazwa] = ilosc

def przyjmij_dostawe(magazyn):
  nazwa = input("Podaj nazwę towaru: ")
  if nazwa not in magazyn:
    print(f"Produkt '{nazwa}' nie istnieje w magazynie. Dodaj go najpierw.")
    return
  ilosc = int(input("Podaj ilość do przyjęcia: "))
  magazyn[nazwa] += ilosc

def wydaj_towar(magazyn):
  nazwa = input("Podaj nazwę towaru: ")
  if nazwa not in magazyn:
    print(f"Produkt '{nazwa}' nie istnieje w magazynie.")
    return
  ilosc = int(input("Podaj ilość do wydania: "))
  if ilosc > magazyn[nazwa]:
    print(f"Niewystarczająca ilość produktu '{nazwa}' w magazynie.")
    return
  magazyn[nazwa] -= ilosc

def sprawdz_stan(magazyn):
  nazwa = input("Podaj nazwę towaru: ")
  if nazwa not in magazyn:
    print(f"Produkt '{nazwa}' nie istnieje w magazynie.")
    return
  print(f"Stan produktu '{nazwa}': {magazyn[nazwa]}")

def pokaz_calosc(magazyn):
  print("Stan magazynu:")
  for nazwa, ilosc in magazyn.items():
    print(f"  {nazwa}: {ilosc}")

def szukaj_produktu(magazyn):
  nazwa = input("Podaj nazwę towaru: ")
  if nazwa in magazyn:
    print(f"Produkt '{nazwa}' znajduje się w magazynie. Stan: {magazyn[nazwa]}")
  else:
    print(f"Produkt '{nazwa}' nie znajduje się w magazynie.")

glowny_magazyn = {}

while True:
  print("1 - Dodaj nowy towar")
  print("2 - Przyjmij dostawę")
  print("3 - Wydaj towar")
  print("4 - Sprawdź stan produktu")
  print("5 - Pokaż cały magazyn")
  print("6 - Szukaj produktu")
  print("7 - Wyjście")
  wybor = input("Wybierz opcję: ")

  if wybor == "1":
    dodaj_towar(glowny_magazyn)
  elif wybor == "2":
    przyjmij_dostawe(glowny_magazyn)
  elif wybor == "3":
    wydaj_towar(glowny_magazyn)
  elif wybor == "4":
    sprawdz_stan(glowny_magazyn)
  elif wybor == "5":
    pokaz_calosc(glowny_magazyn)
  elif wybor == "6":
    szukaj_produktu(glowny_magazyn)
  elif wybor == "7":
    print("Wyjście z programu.")
    break
  else:
    print("Nieprawidłowy wybór. Spróbuj ponownie.")