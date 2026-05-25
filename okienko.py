import tkinter as tk

def kilk():
  print("klik")

root = tk.Tk()

label = tk.Label(root, text="Witaj")
label.pack()

button = tk.Button(root, text="Kliknij mnie", command=kilk)
button.pack()

e1 = tk.Entry(root)
e1.pack()
e2 = tk.Entry(root)
e2.pack()

def wlacz():
  print("Włączono")
  label.config(text="Włączono")

def wylacz():
  print("Wyłączono")
  label.config(text="Wyłączono")

button_on = tk.Button(root, text="Włącz", command=wlacz)
button_on.pack()

button_off = tk.Button(root, text="Wyłącz", command=wylacz)
button_off.pack()

def pokaz():
  imie = e1.get()
  nazwisko = e2.get()
  label.config(text=f"Cześć, {imie} {nazwisko}!")

button_show = tk.Button(root, text="Pokaż", command=pokaz)
button_show.pack()

root.mainloop()