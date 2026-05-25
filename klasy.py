# class Gracz:
#     def __init__(self, imie, level, monety):
#         self.imie = imie
#         self.poziom = level
#         self.monety = monety
#     def __str__(self):
#         return f"Gracz: {self.imie}, Poziom: {self.poziom}, Monety: {self.monety}"
#     def dodaj_monety(self, ilosc):
#         self.monety += ilosc
#         print(f"{self.imie} otrzymał {ilosc} monet.")
#     def dodaj_poziom(self, ilosc):
#         self.poziom += ilosc
#         print(f"{self.imie} awansował na poziom {self.poziom}.")

# nick = input("Podaj imię gracza: ")
# poziom = int(input("Podaj poziom gracza: "))
# monety = int(input("Podaj ilość monet: "))

# gracz = Gracz(nick, poziom, monety)
# print(gracz)

# gracz.dodaj_monety(50)
# gracz.dodaj_poziom(1)

# print(gracz)

class Klient:
  def __init__(self, imie, nazwisko):
    self.imie = imie
    self.nazwisko = nazwisko
  def __str__(self):
    return f"Klient: {self.imie} {self.nazwisko}"
  
class KontoBankowe:
  def __init__(self, wlasciciel, numer, saldo):
    self.wlasciciel = wlasciciel
    self.numer = numer
    self.saldo = saldo
  def __str__(self):
    return f"Konto bankowe klienta {self.wlasciciel}, Numer: {self.numer}, Saldo: {self.saldo:.2f} zł"
  def wplata(self, kwota):
    self.saldo += kwota
    print(f"Wpłacono {kwota:.2f} zł. Nowe saldo: {self.saldo:.2f} zł")
  def wyplata(self, kwota):
    if kwota > self.saldo:
      print("Niewystarczające środki na koncie.")
      return
    self.saldo -= kwota
    print(f"Wypłacono {kwota:.2f} zł. Nowe saldo: {self.saldo:.2f} zł")

imie = input("Podaj imię klienta: ")
nazwisko = input("Podaj nazwisko klienta: ")
numer = input("Podaj numer konta: ")
saldo = float(input("Podaj początkowe saldo: "))

klient = Klient(imie, nazwisko)
konto = KontoBankowe(klient, numer, saldo)
print(klient)
print(konto)