import tkinter as tk
import time
window = tk.Tk()
window.geometry("800x500")

#Starting Screen
if True:
    count = 0
    test = tk.Canvas(window)
    test.pack()
    conbutton = tk.Button(window, text = "Continue", command = count += 1)
    conbutton.pack()
    if count == 0:
        test.create_text(200, 100, text = "You Are LeBron", font = ("Arial", 20))
    if count == 1:
        test.delete("All")
        test.create_text(200, 100, text = "You Must Defeat them ALL", font = ("Arial", 20))
    if count == 2:
        test.delete("All")
        test.create_text(200, 100, text = "Good Luck", font = ("Arial", 20))
    





window.mainloop()