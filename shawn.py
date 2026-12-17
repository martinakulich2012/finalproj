import tkinter as tk
import time
window = tk.Tk()
window.geometry("800x500")
count = 0


#Starting Screen
if True:
    start = tk.Canvas(window)
    start.pack()

    def startcut():
        start.itemconfig(id, text = "You are Lebron")
        start.coords(id, 200, 150)
        window.update()
        time.sleep(3)

        start.itemconfig(id, text = "You must defeat them all")
        window.update()
        time.sleep(3)

        start.itemconfig(id, text = "Black Jesus is expecting you...")
        window.update()
        time.sleep(5)

        start.destroy()
        conbutton.destroy()
    
    conbutton = tk.Button(window, text = "Continue", command = startcut)
    
    id = start.create_text(150, 75, text="", font=("Arial", 25))
    
    conbutton.pack()
    





window.mainloop()