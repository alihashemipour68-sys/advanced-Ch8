path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\data3.txt"
with open(path,mode='r') as file:
    s=file.read()
    print(s)

print(file.closed)