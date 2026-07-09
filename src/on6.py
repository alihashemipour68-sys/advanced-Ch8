from random import randint

n = 15


ls = [randint(-9, 9) for i in range(n)]


A = [i for i in ls if i >= 0]
#B =
#C =

print(f"List: {ls}")
print('-' * 20)
print(f"A: {A}")

# ls = [item loop]
# A = [item loop if ]