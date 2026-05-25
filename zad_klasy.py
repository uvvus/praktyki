#z.1
# class Uczen:
#   def __init__(self, imie, nazwisko, klasa, srednia):
#     self.imie = imie
#     self.nazwisko = nazwisko
#     self.klasa = klasa
#     self.srednia = srednia
#   def pokaz_dane(self):
#     print(f"Uczeń: {self.imie} {self.nazwisko}, Klasa: {self.klasa}, Średnia: {self.srednia:.2f}")
#   def podbij_srednia(self, nowa_srednia):
#     self.srednia = nowa_srednia

# imie = input("Podaj imię ucznia: ")
# nazwisko = input("Podaj nazwisko ucznia: ")
# klasa = input("Podaj klasę ucznia: ")
# srednia = float(input("Podaj średnią ucznia: "))

# uczen = Uczen(imie, nazwisko, klasa, srednia)
# uczen.pokaz_dane()
# nowa_srednia = float(input("Podaj nową średnią ucznia: "))
# uczen.podbij_srednia(nowa_srednia)
# uczen.pokaz_dane()

#z.2
class instruktor:
  def __init__(self, imie, nazwisko, nummer_uprawnienia):
    self.imie = imie
    self.nazwisko = nazwisko
    self.numer_uprawnienia = nummer_uprawnienia
  def pokaz_dane(self):
    print(f"Instruktor: {self.imie} {self.nazwisko}, Numer uprawnienia: {self.numer_uprawnienia}")

class samochod:
  def __init__(self, marka, model, rok_produkcji, ilosc_paliwa):
    self.marka = marka
    self.model = model
    self.rok_produkcji = rok_produkcji
    self.ilosc_paliwa = ilosc_paliwa
  def pokaz_dane(self):
    print(f"Samochód: {self.marka} {self.model}, Rok produkcji: {self.rok_produkcji}, Ilość paliwa: {self.ilosc_paliwa}")
  def spal_paliwo(self, ilosc):
    if ilosc > self.ilosc_paliwa:
      print("Niewystarczająca ilość paliwa.")
      return
    self.ilosc_paliwa -= ilosc
    print(f"Spalono {ilosc} jednostek paliwa. Pozostało: {self.ilosc_paliwa}")

class kursant:
  def __init__(self, imie, nazwisko, poziom_umiejętności):
    self.imie = imie
    self.nazwisko = nazwisko
    self.poziom_umiejętności = poziom_umiejętności
  def pokaz_dane(self):
    print(f"Kursant: {self.imie} {self.nazwisko}, Poziom umiejętności: {self.poziom_umiejętności}")
  def odbyta_lekcja(self):
    self.poziom_umiejętności += 1
    print(f"{self.imie} odbył lekcję. Poziom umiejętności: {self.poziom_umiejętności}")

class lekcja_jazdy:
  def __init__(self, instruktor, samochod, kursant, liczba_godzin):
    self.instruktor = instruktor
    self.samochod = samochod
    self.kursant = kursant
    self.liczba_godzin = liczba_godzin
  def pokaz_podsumowanie(self):
    print("Dane lekcji jazdy:")
    self.instruktor.pokaz_dane()
    self.samochod.pokaz_dane()
    self.kursant.pokaz_dane()
    print(f"Liczba godzin: {self.liczba_godzin}")
  def odbyta_lekcja(self):
    self.kursant.odbyta_lekcja()
    self.samochod.spal_paliwo(10 * self.liczba_godzin)
  def dodaj_godzine(self):
    self.liczba_godzin += 1
    print(f"Dodano godzinę. Nowa liczba godzin: {self.liczba_godzin}")

