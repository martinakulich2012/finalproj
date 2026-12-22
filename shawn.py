import tkinter as tk
import time
window = tk.Tk()
window.geometry("800x500")



#Starting Screen
enablescreen = False
if enablescreen == True:
    start = tk.Canvas(window)
    start.pack()

    def startcut():
        start.itemconfig(id, text = "You are Lebron")
        start.coords(id, 200, 150)
        window.update()
        time.sleep(3)

        #start.itemconfig(id, text = "You must defeat them all")
        window.update()
        time.sleep(3)

        start.itemconfig(id, text = "Black Jesus is expecting you...")
        window.update()
        time.sleep(5)

        #start.destroy()
        conbutton.destroy()
    
    conbutton = tk.Button(window, text = "Continue", command = startcut)
    
    id = start.create_text(150, 75, text="", font=("Arial", 25))
    
    conbutton.pack()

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
    def switch(name):
        if name == 0:
            move1.config(text = "Purchased", state = tk.DISABLED)

        if name == 1:
            move2.config(text = "Purchased", state = tk.DISABLED)

        if name == 2:
            move3.config(text = "Purchased", state = tk.DISABLED)

        if name == 3:
            move4.config(text = "Purchased", state = tk.DISABLED)

        if name == 4:
            move5.config(text = "Purchased", state = tk.DISABLED)

        if name == 5:
            move6.config(text = "Purchased", state = tk.DISABLED)

        if name == 6:
            move7.config(text = "Purchased", state = tk.DISABLED)

        if name == 7:
            move8.config(text = "Purchased", state = tk.DISABLED)

        if name == 8:
            move9.config(text = "Purchased", state = tk.DISABLED)


    if True:
        window.rowconfigure(0, minsize = 100)
        currency = tk.Label(window, text = "Place Holder")
        move1 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(0))
        move2 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(1))
        move3 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(2))
        move4 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(3))
        move5 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(4))
        move6 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(5))
        move7 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(6))
        move8 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(7))
        move9 = tk.Button(window, text = "PUT MOVE NAME", width = 20, height = 4, command = lambda: switch(8))
        currency.grid(row = 0, column = 2)
        move1.grid(row = 2, column = 0, pady = 25, padx = 65)
        move2.grid(row = 2, column = 2, padx = 50)
        move3.grid(row = 2, column = 4, padx = 50)
        move4.grid(row = 3, column = 0, pady = 25, padx = 65)
        move5.grid(row = 3, column = 2, pady = 25, padx = 50)
        move6.grid(row = 3, column = 4, pady = 25, padx = 50)
        move7.grid(row = 6, column = 0, pady = 25, padx = 65)
        move8.grid(row = 6, column = 2, pady = 25, padx = 50)
        move9.grid(row = 6, column = 4, pady = 25, padx = 50)

def selectbattle():
    window.rowconfigure(0, minsize = 200)
    Bgobert = tk.Button(window, text = "Rudy Gobert", width = 20, height = 2)
    Bdurant = tk.Button(window, text = "Kevin Durant", width = 20, height = 2)
    Bkareem = tk.Button(window, text = "Kareem Abdul Jabar", width = 20, height = 2)
    Bbird = tk.Button(window, text = "Larry Bird", width = 20, height = 2)
    Bcurry = tk.Button(window, text = "Stephen Curry", width = 20, height = 2)
    Bjordan = tk.Button(window, text = "Michael Jordan", width = 20, height = 2)
    #CHECK THE BUTTONS
    Bgobert.grid(row = 0, column = 0, padx = 20)
    Bdurant.grid(row = 0, column = 1)
    Bkareem.grid(row = 1, column = 0, padx = 20)
    Bbird.grid(row = 1, column = 1, padx = 20)
    Bcurry.grid(row = 2, column = 0, padx = 20)
    Bjordan.grid(row = 2, column = 1, padx = 20)

def mainmenu():
    window.rowconfigure(0, minsize = 100)
    battleb = tk.Button(window, text = "Battle with a player", width = 20, height = 4, command = lambda: selectbattle())
    skillshopb = tk.Button(window, text = "Skills", width = 20, height = 4)
    skillsetb = tk.Button(window, text = "My Player", width = 20, height = 4)
    battleb.grid(row = 2, column = 0, pady = 10, padx = 40)
    skillshopb.grid(row = 3, column = 0, pady = 10)
    skillsetb.grid(row = 4, column = 0, pady = 10)

mainmenu()


window.mainloop()