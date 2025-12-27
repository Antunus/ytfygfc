from tkinter import *
from tkinter import messagebox
root = Tk()
root.geometry("500x500")
def msg():
    messagebox.showwarning("Warning","This is a warning message")

# Adding button a widget to window
btn = Button(root, text="Scan for viruses", command=msg)
btn.place(x=40, y=80)

#Entering the main event loop
root.mainloop()
