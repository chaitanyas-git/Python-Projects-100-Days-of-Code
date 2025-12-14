# counting the occurance of special character
count = 0
word = input("Enter a word with special characters : ")

for i in word:
    if i.isalpha():
        pass
    elif i.isdigit():
        pass
    else:
        count = count+1
print("Number of special character/s in the string is : ", count)