def multi(x,y):
    if isinstance(x,int) and isinstance(y,int):
        temp=x*y
        return temp
    else:
        raise NameError("Error Name")

# print(multi(5,"A"))
print(multi(5,6))
