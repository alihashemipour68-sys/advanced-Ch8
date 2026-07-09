from random import randint

n = 10

# ls = [item loop]
ls = [randint(-9, 9) for i in range(n)]

print(f"List: {ls}")


n = 11

# ls = [item loop]
#ls = [randint(-9, 9) for i in range(n)]

ls = [i for i in range(n)]

print(f"List: {ls}")

