path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data.txt"

# print(path)

file=open(path,mode='r')
#--------------------------------
# str_1=file.read()
# str_2=file.readline()
str_5=file.readline(4)
# str_3=file.readlines()
# str_4=file.write()
# print(str_1)
# print(type(str_1))
# print(str_2)
# print(str_3)
# print(str_4)
print(str_5)
#--------------------------------

file.close()