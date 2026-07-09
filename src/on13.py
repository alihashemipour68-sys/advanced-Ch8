from tkinter import *
def processOK():
    print("OK button is clicked")
def processCancel():
    print("Cancel button is clicked")


root=Tk()
root.title("Game")
root.geometry("500x200")
#--------------------
lb=Label(root,text="Color")
lb.pack()

btOK=Button(root,text="OK",fg='red',command=processOK)
btOK.pack()

btCanccel=Button(root,text="Cancel",fg='yellow',command=processCancel)
btCanccel.pack()

#--------------



root.mainloop()