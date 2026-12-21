import tkinter as tk

root = tk.Tk()
root.title("Grid example")

tk.Label(root, text="Name:").grid(
    row=0, column=0, padx=5, pady=5, sticky="w"
)

name_entry = tk.Entry(root)
name_entry.grid(
    row=0, column=1, padx=5, pady=5, sticky="ew"
)

tk.Label(root, text="Email:").grid(
    row=1, column=0, padx=5, pady=5, sticky="w"
)

email_entry = tk.Entry(root)
email_entry.grid(
    row=1, column=1, padx=5, pady=5, sticky="ew"
)

root.columnconfigure(1, weight=1)

root.mainloop()
