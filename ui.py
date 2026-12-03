import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models import Contact


class ContactApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book System")
        self.root.geometry("820x560")
        self.root.configure(bg="#1a1a2e")

        self.db          = Database()
        self.selected_id = None   # Abhi koi contact select nahi

        self.build_ui()
        self.load_all()

    # ── UI banao ──────────────────────────────────────────────
    def build_ui(self):

        # --- Title bar ---
        title_frame = tk.Frame(self.root, bg="#16213e", pady=8)
        title_frame.pack(fill="x")
        tk.Label(
            title_frame,
            text="Contact Book System",
            font=("Segoe UI", 17, "bold"),
            bg="#16213e", fg="#14BDAC"
        ).pack()

        # --- Main area ---
        main = tk.Frame(self.root, bg="#1a1a2e")
        main.pack(fill="both", expand=True, padx=12, pady=8)

        self.build_form(main)
        self.build_table(main)

    # ── Form (left side) ──────────────────────────────────────
    def build_form(self, parent):

        form = tk.LabelFrame(
            parent, text=" Contact Details ",
            font=("Segoe UI", 9, "bold"),
            bg="#16213e", fg="#14BDAC", bd=2
        )
        form.pack(side="left", fill="y", padx=(0, 10))

        # Input fields
        labels = ["Name  *", "Phone *", "Email", "Address"]
        keys   = ["name",    "phone",   "email", "address"]
        self.entries = {}

        for label, key in zip(labels, keys):
            tk.Label(form, text=label, font=("Segoe UI", 9),
                     bg="#16213e", fg="#a8b2d8").pack(anchor="w", padx=12, pady=(8, 1))

            entry = tk.Entry(form, font=("Segoe UI", 10),
                             bg="#0f3460", fg="white",
                             insertbackground="white",
                             relief="flat", width=26)
            entry.pack(padx=12, ipady=4)
            self.entries[key] = entry

        # Search field
        tk.Label(form, text="Search", font=("Segoe UI", 9),
                 bg="#16213e", fg="#a8b2d8").pack(anchor="w", padx=12, pady=(14, 1))

        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self.search_contacts())

        tk.Entry(form, textvariable=self.search_var,
                 font=("Segoe UI", 10),
                 bg="#0f3460", fg="white",
                 insertbackground="white",
                 relief="flat", width=26).pack(padx=12, ipady=4)

        # Buttons
        btn_frame = tk.Frame(form, bg="#16213e")
        btn_frame.pack(padx=12, pady=12, fill="x")

        buttons = [
            ("Add",    "#27ae60", self.add_contact),
            ("Update", "#e67e22", self.update_contact),
            ("Delete", "#e74c3c", self.delete_contact),
            ("Clear",  "#555555", self.clear_form),
        ]
        for text, color, command in buttons:
            tk.Button(
                btn_frame, text=text,
                bg=color, fg="white",
                font=("Segoe UI", 9, "bold"),
                relief="flat", cursor="hand2",
                command=command
            ).pack(fill="x", pady=2, ipady=5)

    # ── Table (right side) ────────────────────────────────────
    def build_table(self, parent):

        table_frame = tk.Frame(parent, bg="#1a1a2e")
        table_frame.pack(side="right", fill="both", expand=True)

        # Contact count label
        self.count_label = tk.Label(
            table_frame, text="Total: 0",
            font=("Segoe UI", 9), bg="#1a1a2e", fg="#a8b2d8"
        )
        self.count_label.pack(anchor="e", pady=(0, 4))

        # Table style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
                        background="#0f3460", foreground="white",
                        fieldbackground="#0f3460", rowheight=28,
                        font=("Segoe UI", 9))
        style.configure("Treeview.Heading",
                        background="#16213e", foreground="#14BDAC",
                        font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", "#0D7377")])

        # Treeview columns
        columns = ("ID", "Name", "Phone", "Email", "Address")
        self.tree = ttk.Treeview(table_frame, columns=columns,
                                 show="headings", selectmode="browse")

        col_widths = {"ID": 35, "Name": 130, "Phone": 110, "Email": 150, "Address": 150}
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=col_widths[col], anchor="center")

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

        # Row click event
        self.tree.bind("<<TreeviewSelect>>", self.on_row_click)

    # ── CRUD Functions ────────────────────────────────────────

    def add_contact(self):
        # Form se data lo
        name    = self.entries["name"].get().strip()
        phone   = self.entries["phone"].get().strip()
        email   = self.entries["email"].get().strip()
        address = self.entries["address"].get().strip()

        # Contact object banao aur validate karo
        contact = Contact(name=name, phone=phone, email=email, address=address)

        if not contact.is_valid():
            messagebox.showwarning("Warning", "Name aur Phone zaroori hain!")
            return

        # Database mein save karo
        self.db.add_contact(name, phone, email, address)
        self.clear_form()
        self.load_all()
        messagebox.showinfo("Done", "Contact add ho gaya!")

    def update_contact(self):
        if self.selected_id is None:
            messagebox.showwarning("Warning", "Pehle ek contact select karo!")
            return

        name    = self.entries["name"].get().strip()
        phone   = self.entries["phone"].get().strip()
        email   = self.entries["email"].get().strip()
        address = self.entries["address"].get().strip()

        contact = Contact(name=name, phone=phone, email=email, address=address)

        if not contact.is_valid():
            messagebox.showwarning("Warning", "Name aur Phone zaroori hain!")
            return

        self.db.update_contact(self.selected_id, name, phone, email, address)
        self.clear_form()
        self.load_all()
        messagebox.showinfo("Done", "Contact update ho gaya!")

    def delete_contact(self):
        if self.selected_id is None:
            messagebox.showwarning("Warning", "Pehle ek contact select karo!")
            return

        confirm = messagebox.askyesno("Confirm", "Delete karna chahte ho?")
        if confirm:
            self.db.delete_contact(self.selected_id)
            self.clear_form()
            self.load_all()

    def search_contacts(self):
        keyword = self.search_var.get()
        if keyword == "":
            rows = self.db.get_all()
        else:
            rows = self.db.search(keyword)
        self.fill_table(rows)

    # ── Helper Functions ──────────────────────────────────────

    def load_all(self):
        rows = self.db.get_all()
        self.fill_table(rows)

    def fill_table(self, rows):
        # Pehle table saaf karo
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Phir naya data daalo
        for row in rows:
            self.tree.insert("", "end", values=row)
        self.count_label.config(text=f"Total: {len(rows)}")

    def on_row_click(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        if not values:
            return

        # Selected contact ki ID save karo
        self.selected_id = values[0]

        # Form mein values bharo
        keys = ["name", "phone", "email", "address"]
        for i, key in enumerate(keys):
            self.entries[key].delete(0, tk.END)
            self.entries[key].insert(0, values[i + 1])

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.selected_id = None
        self.search_var.set("")
        self.load_all()

    def on_close(self):
        self.db.close()
        self.root.destroy()
