from random import randint

n = 15


ls = [randint(-9, 9) for i in range(n)]

A = [i for i in ls if i >= 0]
B = ['P' if i >=0 else 'N' for i in ls]
C = ['P' if i > 0 else 'N' if i < 0 else 'Z' for i in ls]


print(f"List: {ls}")
print('-' * 20)
print(f"A: {A}")
print(f"B: {B}")
print(f"C: {C}")

# ls = [item loop]
# A = [item loop if condition]
# B = [item_1 if condition else item_2 loop]
# C = [item_1 if condition1 else item_2  if condition2 else item_3 loop]