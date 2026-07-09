path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch8\T1.txt"


count_all=0
count_space=0
with open(path,mode='r') as file:

    count_alpha=0
    count_digi=0
    for line in file:
        count_all+=len(line)
        for ch in line :
             if ch.isspace():
                count_space+=1
             if ch.isalpha():
                count_alpha+=1 
             if ch.isdigit():
                count_digi+=1
count_all=count_all-count_space
count_punc=count_all-(count_alpha+count_digi)
    
print(f"number of all char is:{count_all}")
print(f"number of digits is:{count_digi}")
print(f"number of alpha is:{count_alpha}")
print(f"number of puncunation is:{count_punc}")