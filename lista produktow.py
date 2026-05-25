from tkinter import *

produkty = []

# Styling
BG = "#f7f9fc"
FG = "#1f2937"
ACCENT = "#2b7cff"
BTN_FG = "white"
ENTRY_BG = "white"

FONT_TITLE = ("Helvetica", 18, "bold")
FONT_SUB = ("Helvetica", 16)
FONT_NORMAL = ("Helvetica", 11)

def pokaz_menu():
    frame_menu.tkraise()


def pokaz_dodawanie():
    frame_dodaj.tkraise()


def pokaz_lista():
    odswiez_liste()
    frame_lista.tkraise()


def dodaj_produkt():
    nazwa = entry_nazwa.get().strip()
    ilosc = entry_ilosc.get().strip()

    if nazwa == "" or ilosc == "":
        info_label.config(text="Wpisz wszystkie dane!")
        return

    try:
        nowa_ilosc = int(ilosc)
    except ValueError:
        info_label.config(text="Ilość musi być liczbą.")
        return

    for idx, produkt in enumerate(produkty):
        if produkt.startswith(f"{nazwa} -"):
            existing_name, existing_qty = produkt.split(" - ", 1)
            try:
                sum_qty = int(existing_qty) + nowa_ilosc
            except ValueError:
                sum_qty = nowa_ilosc
            produkty[idx] = f"{existing_name} - {sum_qty}"
            odswiez_liste()
            entry_nazwa.delete(0, END)
            entry_ilosc.delete(0, END)
            info_label.config(text="Ilość zaktualizowana dla istniejącego produktu.")
            return

    produkty.append(f"{nazwa} - {nowa_ilosc}")
    entry_nazwa.delete(0, END)
    entry_ilosc.delete(0, END)
    info_label.config(text="Produkt dodany!")


def odswiez_liste():
    listbox_produkty.delete(0, END)

    for produkt in produkty:
        listbox_produkty.insert(END, produkt)


def usun_produkt():
    zaznaczony = listbox_produkty.curselection()

    if zaznaczony:
        index = zaznaczony[0]
        produkty.pop(index)
        odswiez_liste()

root = Tk()
root.title("Magazyn")
root.geometry("400x300")
root.configure(bg=BG)
root.option_add("*Font", FONT_NORMAL)
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

frame_menu = Frame(root, bg=BG)
frame_menu.grid(row=0, column=0, sticky="nsew")
frame_menu.grid_rowconfigure(0, weight=1)
frame_menu.grid_columnconfigure(0, weight=1)
content_menu = Frame(frame_menu, bg=BG)
content_menu.grid(row=0, column=0)

Label(content_menu, text="MENU", font=FONT_TITLE, bg=BG, fg=FG).pack(pady=20)

Button(
    content_menu,
    text="Dodaj produkt",
    width=20,
    bg=ACCENT,
    fg=BTN_FG,
    activebackground="#1f62d1",
    relief=FLAT,
    command=pokaz_dodawanie
).pack(pady=10)

Button(
    content_menu,
    text="Lista produktów",
    width=20,
    bg=ACCENT,
    fg=BTN_FG,
    activebackground="#1f62d1",
    relief=FLAT,
    command=pokaz_lista
).pack(pady=10)

frame_dodaj = Frame(root, bg=BG)
frame_dodaj.grid(row=0, column=0, sticky="nsew")
frame_dodaj.grid_rowconfigure(0, weight=1)
frame_dodaj.grid_columnconfigure(0, weight=1)
content_dodaj = Frame(frame_dodaj, bg=BG)
content_dodaj.grid(row=0, column=0)

Label(content_dodaj, text="Dodawanie produktu", font=FONT_SUB, bg=BG, fg=FG).pack(pady=10)

Label(content_dodaj, text="Nazwa produktu", bg=BG, fg=FG).pack()
entry_nazwa = Entry(content_dodaj, bg=ENTRY_BG, bd=1)
entry_nazwa.pack()

Label(content_dodaj, text="Ilość", bg=BG, fg=FG).pack()
entry_ilosc = Entry(content_dodaj, bg=ENTRY_BG, bd=1)
entry_ilosc.pack()

Button(
    content_dodaj,
    text="Dodaj",
    bg=ACCENT,
    fg=BTN_FG,
    activebackground="#1f62d1",
    relief=FLAT,
    command=dodaj_produkt
).pack(pady=10)

Button(
    content_dodaj,
    text="Powrót",
    bg="#e2e8f0",
    fg=FG,
    relief=FLAT,
    command=pokaz_menu
).pack()

info_label = Label(content_dodaj, text="", bg=BG, fg="#166534")
info_label.pack(pady=5)


frame_lista = Frame(root, bg=BG)
frame_lista.grid(row=0, column=0, sticky="nsew")
frame_lista.grid_rowconfigure(0, weight=1)
frame_lista.grid_columnconfigure(0, weight=1)
content_lista = Frame(frame_lista, bg=BG)
content_lista.grid(row=0, column=0)

Label(content_lista, text="Lista produktów", font=FONT_SUB, bg=BG, fg=FG).pack(pady=10)

listbox_produkty = Listbox(content_lista, width=30, height=10, bg=ENTRY_BG, fg=FG, selectbackground=ACCENT)
listbox_produkty.pack()

Button(
    content_lista,
    text="Usuń",
    bg="#ef4444",
    fg=BTN_FG,
    relief=FLAT,
    command=usun_produkt
).pack(pady=5)

Button(
    content_lista,
    text="Powrót",
    bg="#e2e8f0",
    fg=FG,
    relief=FLAT,
    command=pokaz_menu
).pack()


pokaz_menu()

root.mainloop()