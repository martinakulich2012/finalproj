import tkinter as tk
import time

def replace_three_times():
    # First replacement
    canvas.itemconfig(text_id, text="First text")
    root.update()      # force redraw
    time.sleep(0.5)    # pause so you can see it

    # Second replacement
    canvas.itemconfig(text_id, text="Second text")
    root.update()
    time.sleep(0.5)

    # Third replacement
    canvas.itemconfig(text_id, text="Third text")
    root.update()
    time.sleep(0.5)

root = tk.Tk()

canvas = tk.Canvas(root, width=300, height=150)
canvas.pack()

text_id = canvas.create_text(150, 75, text="Original", font=("Arial", 20))

button = tk.Button(root, text="Replace 3 Times", command=replace_three_times)
button.pack()

root.mainloop()