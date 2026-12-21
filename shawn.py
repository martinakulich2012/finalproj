import tkinter as tk
import time
window = tk.Tk()
window.geometry("800x500")



#Starting Screen
enablescreen = True
if enablescreen == True:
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

#battles
def battle():
    #POSSIBLE ISSUE CAUSER
    window.rowconfigure(0, minsize = 280)


    #in button command should be function to remove hp
    move1 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4)
    move2 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4)
    move3 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4)
    move4 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4)
    defence = tk.Button(window, text = "Defend", width = 20, height = 4)
    run = tk.Button(window, text = "Run", width = 20, height = 4)



    move1.grid(row = 2, column = 0, padx = 25)
    move2.grid(row = 2, column = 1, padx = 25)
    move3.grid(row = 2, column = 2, padx = 25)
    move4.grid(row = 2, column = 3, padx = 25)
    defence.grid(row = 3, column = 0, pady = 25)
    run.grid(row = 3, column = 3, pady = 25)

def moveshop():
    move1 = tk.Button(window, )





window.mainloop()