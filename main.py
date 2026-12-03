import tkinter as tk
from ui import ContactApp

# App start karo
root = tk.Tk()
app  = ContactApp(root)

# Window band hone par database connection close karo
root.protocol("WM_DELETE_WINDOW", app.on_close)

root.mainloop()
