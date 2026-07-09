path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data.txt"

# print(path)

file=open(path,mode='r')
#--------------------------------
s=file.readline()
print(s)
while s!='':
    s=file.readline()
    print(s)
    
#--------------------------------

file.close()