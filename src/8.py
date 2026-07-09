path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data2.txt"
import random
import string


# print(path)

file=open(path,mode='w')
#--------------------------------
for i in range(10):
    y=random.randint(0,9)

    file.write(f"{y} ")
    
#--------------------------------

file.close()
