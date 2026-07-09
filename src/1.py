'''
temp=lambda(x,y,z)=(x+y+z)/3


score=eval(input('enter your number:'))

print('pass') if score>=10 else print('failed')



from random import randint

n=10

ls=[randint(-9,9) for i in range(n)]
print(ls)


from random import randint

n=20

ls=[i for i in range(21)]
print(ls)

from random import randint

n=15

ls=[randint(-9,9) for i in range(n)]
A=[i for i in ls if i>=0]

print(A)

from random import randint

n=15

ls=[randint(-9,9) for i in range(n)]
B=[ 'p' if i>=0  else 'N' for i in ls ]
C=[ 'p' if i>0  elif i<0 'N' else 'Zero' for i in ls ]

print(B)

ls=[0 for i in range(3)]
ls2=[ls for i in range(4)]
print(ls2)



from tkinter import *
root=Tk()
root.title("Game")
root.geometry("500x200")
#-------------
lb=Label(root,text="Name:Ali.HP")

lb.pack()



#--------------



root.mainloop()


from tkinter import *
root=Tk()
root.title("Game")
root.geometry("500x200")
#-------------
lb_1=Label(root,text="Label_1",bg="yellow",fg="Green")
lb_1.pack()

lb_2=Label(root,text="Label_2",bg="blue",fg="Green")
lb_2.pack()

lb_3=Label(root,text="Label_3",bg="orange",fg="Green")
lb_3.pack()

lb_4=Label(root,text="Label_4",bg="purple",fg="Green")
lb_4.pack()




#--------------



root.mainloop()

from tkinter import *
root=Tk()
root.title("Game")
root.geometry("500x200")
#-------------
lb=Label(root,text="Color")
lb.pack()

b=Button(root,text="Click Me.")
b.pack()
#--------------



root.mainloop()
'''
