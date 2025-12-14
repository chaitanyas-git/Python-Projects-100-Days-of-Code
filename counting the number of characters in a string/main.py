# count the number of characters in a string
count = 0
Word = input("Enter a word : ")
for i in Word:
    if i.isalpha():
        count += 1
print(count)


