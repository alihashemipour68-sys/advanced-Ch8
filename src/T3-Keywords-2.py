import keyword 
path=r"C:\Users\azarakhsh\Desktop\Python\CH7\MenchComel.py"

count=0
with open(path,mode='r') as file:

  
    for line in file:
            line=line.split()
            for ch in line:
                    if keyword.iskeyword(ch): 
                            print ( ch + " is a python keyword") 
                            count+=1

print(count)
