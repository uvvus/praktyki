import tkinter
root = tkinter.Tk()
#z.1
# def klik():
#   label.config(text="tak")

# def klik2():
#   label.config(text="nie")

# def klik3():
#   label.config(text="może")
  
# label = tkinter.Label(root, text="tekst")
# label.pack()

# button1 = tkinter.Button(root, text="Tak", command=klik)
# button1.pack()
# button2 = tkinter.Button(root, text="Nie", command=klik2)
# button2.pack()
# button3 = tkinter.Button(root, text="Może", command=klik3)
# button3.pack()

#z.2
# def sprawdz():
#   tekst = entry.get()
#   if tekst != "":
#     label.config(text=f"Wpisałeś: {tekst}")
#   else:
#     label.config(text="Proszę wpisać jakiś tekst")

# label = tkinter.Label(root, text="Wpisz jakiś tekst")
# label.pack()
# entry = tkinter.Entry(root)
# entry.pack()
# button = tkinter.Button(root, text="Sprawdź", command=sprawdz)
# button.pack()

#z.3
e1 = tkinter.Entry(root)
label = tkinter.Label(root, text="Wpisz swoje imię i nazwisko")
label.pack()
e1.pack()
def pokaz():
  tekst = e1.get()
  if tekst != "":
    label.config(text=f"Cześć, {tekst}!")
  else:
    label.config(text="Proszę wpisać swoje imię i nazwisko")
button = tkinter.Button(root, text="Pokaż", command=pokaz)
button.pack()

button1 = tkinter.Button(root, text="Nie dam", command=lambda: label.config(text="Okej :("))
button1.pack()

button2 = tkinter.Button(root, text="Wyłącz", command=root.destroy)
button2.pack()
root.mainloop()