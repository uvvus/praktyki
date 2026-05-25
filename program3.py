#z.1
liczba_uczniow = int(input("Podaj liczbę uczniów: "))
imiona = []
srednie = []
for i in range(liczba_uczniow):
  imie = input("Podaj imię ucznia: ")
  imiona.append(imie)
  liczba_ocen = int(input("Podaj liczbę ocen: "))
  s = 0.0
  for j in range(liczba_ocen):
    s += float(input("Podaj ocenę: "))
  avg = s / liczba_ocen if liczba_ocen > 0 else 0
  srednie.append(avg)

for i in range(len(imiona)):
  print(imiona[i], f"{srednie[i]:.2f}")

if srednie:
  maks = max(srednie)
  najlepsze = [imiona[i] for i in range(len(imiona)) if srednie[i] == maks]
  print("Najwyższa średnia:", f"{maks:.2f}")
  print("Kto ma najwyższą średnią:", ", ".join(najlepsze))

#z.2
saldo = 1000
while True:
  print("1. Wpłata")
  print("2. Wypłata")
  print("3. Sprawdź saldo")
  print("4. Wyjście")
  wybor = input("Wybierz opcję: ")
  
  if wybor == "1":
    kwota = float(input("Podaj kwotę do wpłaty: "))
    saldo += kwota
    print(f"Wpłacono {kwota:.2f}. Nowe saldo: {saldo:.2f}")
  elif wybor == "2":
    kwota = float(input("Podaj kwotę do wypłaty: "))
    if kwota > saldo:
      print("Niewystarczające środki.")
    else:
      saldo -= kwota
      print(f"Wypłacono {kwota:.2f}. Nowe saldo: {saldo:.2f}")
  elif wybor == "3":
    print(f"Twoje saldo to: {saldo:.2f}")
  elif wybor == "4":
    print("Do widzenia!")
    break
  else:
    print("Nieprawidłowy wybór, spróbuj ponownie.")
#z.3
cena_pizzy = 10
for i in range(3):
  dodatek = input("Podaj dodatek do pizzy: ")
  if dodatek.lower() == "ser":
    cena_pizzy += 2
  elif dodatek.lower() == "szynka":
    cena_pizzy += 3
  elif dodatek.lower() == "pieczarki":
    cena_pizzy += 2
  elif dodatek.lower() == "ananas":
    cena_pizzy += 3
  elif dodatek.lower() == "kukurydza":
    cena_pizzy += 1
  else:
    print("Nieznany dodatek")
print(f"Całkowity koszt pizzy: {cena_pizzy:.2f}")
#z.4
ilosc_zawodnikow = int(input("Podaj liczbę zawodników: "))
zawodnicy = []
for i in range(ilosc_zawodnikow):
  imie = input("Podaj imię zawodnika: ")
  zawodnicy.append(imie)
  for j in range(5):
    wynik = float(input(f"Podaj wynik zawodnika {imie} (próba {j+1}): "))
    zawodnicy.append(wynik)
najlepsza_suma = -1
najlepszy_zawodnik = ""
for i in range(0, len(zawodnicy), 6):
  imie = zawodnicy[i]
  wyniki = zawodnicy[i+1:i+6]
  suma = sum(wyniki)
  print(f"Zawodnik: {imie}, Suma punktów: {suma:.2f}")
  if suma > najlepsza_suma:
    najlepsza_suma = suma
    najlepszy_zawodnik = imie

najlepsi = []
for i in range(0, len(zawodnicy), 6):
  imie = zawodnicy[i]
  suma = sum(zawodnicy[i+1:i+6])
  if suma == najlepsza_suma:
    najlepsi.append(imie)

if len(najlepsi) == 1:
  print(f"Najlepszy zawodnik: {najlepsi[0]}, Liczba punktów: {najlepsza_suma:.2f}")
else:
  print(f"Najlepsi zawodnicy: {', '.join(najlepsi)}, Liczba punktów: {najlepsza_suma:.2f}")
#z.5
while True:
  print("Menu:")
  print("1. bilet normalny")
  print("2. bilet ulgowy")
  print("3. sprawdź kwotę")
  print("0. wyjście")
  wybor = input("Wybierz opcję: ")
  kwota = 0
  if wybor == "1":
    print("Wybrałeś bilet normalny, koszt: 8 zł")
    kwota += 8
  elif wybor == "2":
    print("Wybrałeś bilet ulgowy, koszt: 4 zł")
    kwota += 4
  elif wybor == "3":
    print(f"Kwota do zapłaty: {kwota:.2f} zł")
  elif wybor == "0":
    print("Do widzenia!")
    break
  else:
    print("Nieprawidłowy wybór, spróbuj ponownie.")

