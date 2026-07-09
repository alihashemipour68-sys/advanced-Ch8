#Python code to demonstrate working of iskeyword() 
import keyword 
  
# print ("The list of keywords is : ") 
# print (keyword.kwlist) 
  
  
s = "for yguhijkjlk and ;lkjhjkl if lkjhjk else ghjklkjh elif hjkl"

count=0
s=s.split()
# print(s)
for ch in s:
    
        if keyword.iskeyword(ch): 
                print ( ch + " is a python keyword") 
                count+=1

print(count)
