#z.1
# liczba_pkt = int(input("Podaj liczbę punktów karnych: "))
# liczba_wykroczen = int(input("Podaj liczbę wykroczeń: "))
# czy_mlody_kierowca = input("Czy kierowca jest młodym kierowcą? (tak/nie): ").strip().lower() == "tak"

# def oblicz_kare(wykroczenia):
#     if wykroczenia == 0:
#         return 0
#     elif 1 <= wykroczenia <= 3:
#         return 500
#     elif 4 <= wykroczenia <= 6:
#         return 1500
#     else:
#         return 3000


# def czy_zabieraja_prawo_jazdy(pkt, czy_mlody_kierowca):
#     if czy_mlody_kierowca:
#         return pkt >= 20
#     return pkt >= 24

# print(oblicz_kare(liczba_wykroczen))
# print(czy_zabieraja_prawo_jazdy(liczba_pkt, czy_mlody_kierowca))

#z.2

# import tkinter as tk

# root = tk.Tk()
# root.title("Kalkulator")
# root.geometry("360x260")

# instruction = tk.Label(root, text="Wpisz nazwę operacji: dodaj, odejmij, pomnoz, podziel, potega, koniec", wraplength=340)
# instruction.pack(pady=(10, 5))

# operation_label = tk.Label(root, text="Operacja:")
# operation_label.pack()
# operation_entry = tk.Entry(root, width=30)
# operation_entry.pack()

# value1_label = tk.Label(root, text="Liczba 1:")
# value1_label.pack()
# value1_entry = tk.Entry(root, width=30)
# value1_entry.pack()

# value2_label = tk.Label(root, text="Liczba 2:")
# value2_label.pack()
# value2_entry = tk.Entry(root, width=30)
# value2_entry.pack()

# result_label = tk.Label(root, text="Wynik: ")
# result_label.pack(pady=(10, 5))


# def calculate():
#     operation = operation_entry.get().strip().lower()
#     if operation == "koniec":
#         root.destroy()
#         return

#     try:
#         x = float(value1_entry.get())
#         y = float(value2_entry.get())
#     except ValueError:
#         result_label.config(text="Wynik: Błąd: wpisz poprawne liczby.")
#         return

#     if operation == "dodaj":
#         result = x + y
#     elif operation == "odejmij":
#         result = x - y
#     elif operation == "pomnoz":
#         result = x * y
#     elif operation == "podziel":
#         if y == 0:
#             result_label.config(text="Wynik: Błąd: dzielenie przez zero.")
#             return
#         result = x / y
#     elif operation == "potega":
#         result = x ** y
#     else:
#         result_label.config(text="Wynik: Błąd: nieznana operacja.")
#         return

#     result_label.config(text=f"Wynik: {result}")

# calculate_button = tk.Button(root, text="Wykonaj", command=calculate)
# calculate_button.pack(pady=(5, 10))

# root.mainloop()

#z.3

# import turtle

# screen = turtle.Screen()
# screen.title("Proste zwierzątko")
# screen.setup(width=500, height=500)

# pen = turtle.Turtle()
# pen.speed(5)
# pen.pensize(3)
# pen.color("brown")

# pen.penup()
# pen.goto(0, -50)
# pen.pendown()
# pen.circle(50)

# pen.penup()
# pen.goto(-20, 30)
# pen.pendown()
# pen.dot(15, "black")
# pen.penup()
# pen.goto(20, 30)
# pen.pendown()
# pen.dot(15, "black")

# pen.penup()
# pen.goto(0, 15)
# pen.pendown()
# pen.dot(12, "pink")

# pen.penup()
# pen.goto(-20, -10)
# pen.pendown()
# pen.setheading(-60)
# pen.circle(25, 120)

# pen.penup()
# pen.goto(-50, 40)
# pen.pendown()
# pen.goto(-80, 80)
# pen.goto(-60, 60)
# pen.penup()
# pen.goto(50, 40)
# pen.pendown()
# pen.goto(80, 80)
# pen.goto(60, 60)

# pen.penup()
# pen.goto(-40, -50)
# pen.pendown()
# pen.setheading(-90)
# pen.circle(40, 180)

# pen.penup()
# pen.goto(40, -90)
# pen.pendown()
# pen.setheading(-30)
# pen.circle(40, 60)

# pen.hideturtle()

# turtle.done()
