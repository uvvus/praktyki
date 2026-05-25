# z.1
# import tkinter as tk
# root = tk.Tk()
# root.configure(bg="#2c3e50")
# mainFrame = tk.Frame(root, bg="#2c3e50", padx=20, pady=20)
# label = tk.Label(root, text="Wpisz swoje imię i nazwisko", font=("Arial", 20), fg="#ecf0f1", bg="#2c3e50", padx=20, pady=10)
# label.pack()
# e1 = tk.Entry(root, bg="#34495e", fg="#ecf0f1", insertbackground="#ecf0f1", relief="flat", font=("Arial", 16))
# e1.pack(pady=10)
# def pokaz():
#   tekst = e1.get()
#   if tekst != "":
#     label.config(text=f"Cześć, {tekst}!")
#   else:
#     label.config(text="Proszę wpisać swoje imię i nazwisko")
# button = tk.Button(root, text="Pokaż", command=pokaz, bg="#2980b9", fg="#ecf0f1", activebackground="#3498db", activeforeground="#ecf0f1")
# button.pack(pady=10)
# mainFrame.pack()
# root.mainloop()