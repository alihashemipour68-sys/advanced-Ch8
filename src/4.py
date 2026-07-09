path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data.txt"

# print(path)

file=open(path,mode='r')
#--------------------------------
count=0
temp=0
for line in file:
    temp+=len(line)
    count+=1
    # print(line)
#--------------------------------

file.close()

print(count)
print(temp)