from tkinter import *

root = Tk()
root.title("Game")
root.geometry("500x200")
# ------------
lb_1 = Label(root, text='Label_1', bg = "red")
lb_1.pack()

lb_2 = Label(root, text='Label_2', bg = "orange")
lb_2.pack()

lb_3 = Label(root, text='Label_3', bg = "magenta")
lb_3.pack()

lb_4 = Label(root, text='Label_4', bg = "#24ac3b")
lb_4.pack()
# ------------
root.mainloop()