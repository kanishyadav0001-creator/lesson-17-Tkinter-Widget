from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("5000x3000")


def msg():
    messagebox.showwarning("Alert", "Stop ! Virus found.")

button = Button(root, text="Scan for virus", command=msg)
button.place(x=40 , y=80)

root.mainloop()