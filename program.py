#z.1
haslo = input("Podaj hasło: ")
if haslo == "admin123":
  print("Dostęp przyznany")
else:
  print("Błędne hasło")

#z.2
wiek = int(input("Podaj swój wiek: "))
if wiek < 18:
  print("Niepełnoletni")
elif wiek >= 18 and wiek <= 64:
  print("Dorosły")
else:
  print("Senior")

#z.3
liczba = int(input("Podaj liczbę: "))
if liczba % 2 == 0:
  print("Parzysta")
else:
  print("Nieparzysta")

#z.4
a = float(input("Podaj pierwszą liczbę: "))
b = float(input("Podaj drugą liczbę: "))
znak = input("Podaj znak działania: ")

if znak == "+":
  print(a+b)
elif znak == "-":
  print(a-b)
elif znak == "*":
  print(a*b)
elif znak == "/":
  print(a/b)
else:
  print("Zły znak")


