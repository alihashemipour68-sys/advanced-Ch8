score = float(input("Enter your score(0-20): "))
while score < 0 or score > 20:
    score = float(input("Try again, Enter your score(0-20): "))

ans = 'Pass' if score >= 10 else "Fail"
print(f"State: {ans}")