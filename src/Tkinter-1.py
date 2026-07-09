from tkinter import *

def b_click():
    print("ok")
root=Tk()
root.title("Game")
root.geometry("500x200")
#--------------------
lb=Label(root,text="color")
lb.pack()

b=Button(root,text="click me!",command=b_click)
b.pack()

#--------------



root.mainloop()