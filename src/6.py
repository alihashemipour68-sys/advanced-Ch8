path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data2.txt"
from random import randint


# print(path)

file=open(path,mode='w')
#--------------------------------
file.write(randint(0,9),end='')
file.write('\nali')
file.write('\nali')
#--------------------------------

file.close()
