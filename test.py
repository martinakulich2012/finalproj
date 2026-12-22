from tkinter import *
import time
root = Tk()
counter_var = StringVar()
counter_var.set(input("hi"))
counter_label = Label(root, textvariable=counter_var)
counter_label.pack()
for i in range(5):
    counter_var.set(str(i))
    root.update_idletasks()
    time.sleep(1)
root.mainloop()