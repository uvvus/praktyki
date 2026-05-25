import tkinter as tk
from tkinter import messagebox

BG = "#2c3e50"
PANEL = "#34495e"
ENTRY_BG = "#2c3e50"
FG = "#ecf0f1"
BTN = "#2980b9"
BTN_ACTIVE = "#3498db"

root = tk.Tk()
root.title("System zgłoszeń")
root.geometry("700x400")
root.configure(bg=BG)

tickets = []

left_frame = tk.Frame(root, bg=BG)
left_frame.pack(side="left", fill="y", padx=10, pady=10)

frm_new = tk.LabelFrame(left_frame, text="Nowe zgłoszenie", padx=10, pady=10, bg=PANEL, fg=FG)
frm_new.pack(fill="x", pady=(0,10))

tk.Label(frm_new, text="Nazwa:", bg=PANEL, fg=FG).grid(row=0, column=0, sticky="w")
entry_name = tk.Entry(frm_new, width=30, bg=ENTRY_BG, fg=FG, insertbackground=FG)
entry_name.grid(row=0, column=1, sticky="w")

tk.Label(frm_new, text="Typ:", bg=PANEL, fg=FG).grid(row=1, column=0, sticky="w")
entry_type = tk.Entry(frm_new, width=30, bg=ENTRY_BG, fg=FG, insertbackground=FG)
entry_type.grid(row=1, column=1, sticky="w")

urgent_var = tk.BooleanVar(value=False)
chk_urgent = tk.Checkbutton(frm_new, text="Pilne", variable=urgent_var, bg=PANEL, fg=FG, selectcolor=PANEL, activebackground=PANEL, activeforeground=FG)
chk_urgent.grid(row=2, column=1, sticky="w")

tk.Label(frm_new, text="Opis:", bg=PANEL, fg=FG).grid(row=3, column=0, sticky="nw")
txt_new_desc = tk.Text(frm_new, height=4, width=22, wrap="word", bg=ENTRY_BG, fg=FG, insertbackground=FG)
txt_new_desc.grid(row=3, column=1, sticky="w")

def add_ticket():
    name = entry_name.get().strip()
    ttype = entry_type.get().strip() or "Inny"
    desc = txt_new_desc.get("1.0", "end").strip()
    urgent = urgent_var.get()
    if not name:
        return
    item = {"name": name, "description": desc, "type": ttype, "urgent": urgent}
    tickets.append(item)
    listbox.insert("end", name)
    new_idx = listbox.size() - 1
    listbox.selection_clear(0, "end")
    listbox.selection_set(new_idx)
    listbox.see(new_idx)
    listbox.event_generate("<<ListboxSelect>>")
    entry_name.delete(0, "end")
    entry_type.delete(0, "end")
    txt_new_desc.delete("1.0", "end")
    urgent_var.set(False)
    update_counter()

btn_add = tk.Button(frm_new, text="Wyślij zgłoszenie", command=add_ticket, bg=BTN, fg=FG, activebackground=BTN_ACTIVE, activeforeground=FG)
btn_add.grid(row=4, column=1, sticky="e", pady=(5,0))

listbox = tk.Listbox(left_frame, width=30, bg=ENTRY_BG, fg=FG, selectbackground=BTN, selectforeground=FG)
listbox.pack(side="left", fill="y")
scroll = tk.Scrollbar(left_frame, command=listbox.yview)
scroll.pack(side="right", fill="y")
listbox.config(yscrollcommand=scroll.set)

def delete_ticket():
    sel = listbox.curselection()
    if not sel:
        return
    if not messagebox.askyesno("Potwierdzenie", "Czy na pewno usunąć zaznaczone zgłoszenie?"):
        return
    idx = sel[0]
    listbox.delete(idx)
    tickets.pop(idx)
    lbl_name_val.config(text="")
    lbl_type_val.config(text="")
    lbl_urgent_val.config(text="")
    txt_desc.delete("1.0", "end")
    update_counter()

btn_delete = tk.Button(left_frame, text="Usuń zaznaczone", command=delete_ticket, bg=BTN, fg=FG, activebackground=BTN_ACTIVE, activeforeground=FG)
btn_delete.pack(fill="x", pady=(5,0))

right_frame = tk.Frame(root, padx=20, pady=10, bg=BG)
right_frame.pack(side="right", fill="both", expand=True)

lbl_name = tk.Label(right_frame, text="Nazwa:", bg=BG, fg=FG)
lbl_name.grid(row=0, column=0, sticky="nw")
lbl_name_val = tk.Label(right_frame, text="", bg=BG, fg=FG)
lbl_name_val.grid(row=0, column=1, sticky="nw")

lbl_type = tk.Label(right_frame, text="Typ:", bg=BG, fg=FG)
lbl_type.grid(row=1, column=0, sticky="nw")
lbl_type_val = tk.Label(right_frame, text="", bg=BG, fg=FG)
lbl_type_val.grid(row=1, column=1, sticky="nw")

lbl_urgent = tk.Label(right_frame, text="Pilne:", bg=BG, fg=FG)
lbl_urgent.grid(row=2, column=0, sticky="nw")
lbl_urgent_val = tk.Label(right_frame, text="", bg=BG, fg=FG)
lbl_urgent_val.grid(row=2, column=1, sticky="nw")

lbl_desc = tk.Label(right_frame, text="Opis:", bg=BG, fg=FG)
lbl_desc.grid(row=3, column=0, sticky="nw")
txt_desc = tk.Text(right_frame, height=12, width=50, wrap="word", bg=ENTRY_BG, fg=FG, insertbackground=FG)
txt_desc.grid(row=3, column=1, sticky="nw")

def on_select(event):
    sel = event.widget.curselection()
    if sel:
        idx = sel[0]
        item = tickets[idx]
        lbl_name_val.config(text=item["name"])
        lbl_type_val.config(text=item["type"])
        lbl_urgent_val.config(text=("Tak" if item["urgent"] else "Nie"))
        txt_desc.delete("1.0", "end")
        txt_desc.insert("1.0", item["description"])

listbox.bind("<<ListboxSelect>>", on_select)

status_frame = tk.Frame(root, bg=BG)
status_frame.pack(side="bottom", fill="x")
counter_text_label = tk.Label(status_frame, text="Ilość zgłoszeń:", bg=BG, fg=FG)
counter_text_label.pack(side="right", padx=(0,5), pady=5)
counter_number_label = tk.Label(status_frame, text="0", font=("Arial", 12, "bold"), bg=BG, fg=FG)
counter_number_label.pack(side="right", padx=10, pady=5)

def update_counter():
    count = len(tickets)
    counter_number_label.config(text=str(count))

update_counter()

root.mainloop()
