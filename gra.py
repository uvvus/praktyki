import random

class Postac:
    def __init__(self, imie, zdrowie, lvl, gold, leczenie_item, mikstury=1):
        self.imie = imie
        self.zdrowie = zdrowie
        self.lvl = lvl
        self.gold = gold
        self.item = leczenie_item
        self.mikstury = mikstury
        self.xp = 0
        self.xp_do_nastepnego = 100

    def atakuj(self, przeciwnik):
        obrazenia = random.randint(5, 15)
        przeciwnik.zdrowie -= obrazenia
        print(f"{self.imie} atakuje {przeciwnik.imie} i zadaje {obrazenia} obrażeń!")

    def czy_zyje(self):
        return self.zdrowie > 0
    
    def pokaz_statystyki(self):
        print(f"Postać: {self.imie}, Zdrowie: {self.zdrowie}, Poziom: {self.lvl}, XP: {self.xp}/{self.xp_do_nastepnego}, Złoto: {self.gold}, Mikstury: {self.mikstury}")

    def ulecz(self, ilosc, item):
        if item != self.item:
            print(f"{self.imie} nie ma {item} i nie może się uleczyć.")
            return

        if self.mikstury > 0:
            self.zdrowie += ilosc
            self.mikstury -= 1
            print(f"{self.imie} używa {item} i odzyskuje {ilosc} zdrowia! Pozostałe mikstury: {self.mikstury}")
        else:
            print(f"{self.imie} nie ma mikstur. Odwiedź sklep, aby kupić więcej.")

    def dodaj_xp(self, xp):
        self.xp += xp
        print(f"{self.imie} zdobywa {xp} punktów doświadczenia!")
        while self.xp >= self.xp_do_nastepnego:
            self.xp -= self.xp_do_nastepnego
            self.lvl += 1
            self.xp_do_nastepnego = int(self.xp_do_nastepnego * 1.5)
            self.zdrowie += 20
            print(f"{self.imie} awansuje na poziom {self.lvl}! Zdrowie rośnie o 20.")
    
class Przeciwnik:
    def __init__(self, imie, zdrowie, nagroda_xp, nagroda_gold):
        self.imie = imie
        self.zdrowie = zdrowie
        self.nagroda_xp = nagroda_xp
        self.nagroda_gold = nagroda_gold

    def czy_zyje(self):
        return self.zdrowie > 0

    def pokaz_statystyki(self):
        print(f"Przeciwnik: {self.imie}, Zdrowie: {self.zdrowie}, Nagroda XP: {self.nagroda_xp}, Nagroda Złota: {self.nagroda_gold}")
    
    def atakuj(self, postac):
        obrazenia = random.randint(3, 10)
        postac.zdrowie -= obrazenia
        print(f"{self.imie} atakuje {postac.imie} i zadaje {obrazenia} obrażeń!")

class Gra:
    def __init__(self, postac, przeciwnik):
        self.postac = postac
        self.przeciwnik = przeciwnik

    def rozpocznij(self):
        print("Gra rozpoczęta!")

        while self.postac.czy_zyje() and self.przeciwnik.czy_zyje():
            print("\nCo chcesz zrobić?")
            print("1 - Atakuj przeciwnika")
            print("2 - Zobacz stan postaci")
            print("3 - Zobacz statystyki potwora")
            print("4 - Otwórz sklep (mikstura 15 złota)")
            print("5 - Użyj mikstury leczniczej")
            wybor = input("Wybierz opcję: ")

            if wybor == "1":
                self.postac.atakuj(self.przeciwnik)
                if not self.przeciwnik.czy_zyje():
                    print(f"{self.przeciwnik.imie} został pokonany!")
                    self.postac.gold += self.przeciwnik.nagroda_gold
                    print(f"{self.postac.imie} zdobywa {self.przeciwnik.nagroda_gold} złota!")
                    self.postac.dodaj_xp(self.przeciwnik.nagroda_xp)
                    break
                self.przeciwnik.atakuj(self.postac)

            elif wybor == "2":
                self.postac.pokaz_statystyki()

            elif wybor == "3":
                self.przeciwnik.pokaz_statystyki()

            elif wybor == "4":
                self.odwiedz_sklep()
                if self.przeciwnik.czy_zyje():
                    self.przeciwnik.atakuj(self.postac)

            elif wybor == "5":
                self.postac.ulecz(30, "mikstura")
                if self.przeciwnik.czy_zyje():
                    self.przeciwnik.atakuj(self.postac)

            else:
                print("Nieprawidłowy wybór. Spróbuj ponownie.")

            if not self.postac.czy_zyje():
                print(f"{self.postac.imie} został pokonany! Gra zakończona.")
                break

    def odwiedz_sklep(self):
        print("W sklepie możesz kupić miksturę leczniczą za 15 złota.")
        print(f"Masz {self.postac.gold} złota.")
        print("1 - Kup miksturę")
        print("2 - Wyjdź ze sklepu")
        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            if self.postac.gold >= 15:
                self.postac.gold -= 15
                self.postac.mikstury += 1
                print(f"Kupiłeś miksturę. Masz teraz {self.postac.mikstury} mikstur.")
            else:
                print("Nie masz wystarczająco złota, aby kupić miksturę.")
        else:
            print("Wychodzisz ze sklepu.")


def wybierz_losowego_przeciwnika():
    przeciwnicy = [
        {"imie": "Goblin", "zdrowie": 50, "nagroda_xp": 20, "nagroda_gold": 10},
        {"imie": "Szkielet", "zdrowie": 60, "nagroda_xp": 25, "nagroda_gold": 15},
        {"imie": "Ork", "zdrowie": 80, "nagroda_xp": 35, "nagroda_gold": 25},
        {"imie": "Czarnoksiężnik", "zdrowie": 45, "nagroda_xp": 40, "nagroda_gold": 30},
        {"imie": "Wilkołak", "zdrowie": 70, "nagroda_xp": 30, "nagroda_gold": 20},
    ]
    szablon = random.choice(przeciwnicy)
    return Przeciwnik(szablon["imie"], szablon["zdrowie"], szablon["nagroda_xp"], szablon["nagroda_gold"])


while True:
    imie = input("Podaj imię swojej postaci: ")
    postac = Postac(imie, zdrowie=100, lvl=1, gold=0, leczenie_item="mikstura", mikstury=1)

    while postac.czy_zyje():
        przeciwnik = wybierz_losowego_przeciwnika()
        print(f"\nWchodzisz do nowej sali i spotykasz {przeciwnik.imie}!")
        gra = Gra(postac, przeciwnik)
        gra.rozpocznij()

        if not postac.czy_zyje():
            print("Twoja postać padła. Koniec wyprawy.")
            break

        while True:
            sklep_przed = input("Czy chcesz odwiedzić sklep przed następnym potworem? (tak/nie): ")
            if sklep_przed.lower() == "tak":
                gra.odwiedz_sklep()
                break
            elif sklep_przed.lower() == "nie":
                break
            else:
                print("Wybierz 'tak' lub 'nie'.")

        kontynuuj = input("Czy chcesz kontynuować dalej w lochu? (tak/nie): ")
        if kontynuuj.lower() != "tak":
            print("Wychodzisz z lochu zwycięsko!")
            break

    ponownie = input("Czy chcesz rozpocząć nową grę? (tak/nie): ")
    if ponownie.lower() != "tak":
        print("Dziękujemy za grę!")
        break