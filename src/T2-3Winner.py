path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data3.txt"
path2=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data4.txt"
import random


# print(path)
with open(path,mode='r') as file:
    x=file.readlines()
    y=random.choices(x,k=3)
    print(x)


with open(path2,mode='w') as file2:
    for i in y:
        file2.write(f"{i}")
with open(path2,mode='r') as file2:
        a=file2.read()
        print(f"Thre Winner is:\n{a}")

# file=open(path,mode='r')
# file2=open(path2,mode='w')
#--------------------------------

#--------------------------------

