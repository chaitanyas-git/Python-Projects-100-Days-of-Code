#armstrong number
'''num = "153"
print(num[1])
a = int(num[1])
power = len(num)
ans = a**power
print(ans)'''

num = input("Enter a number : ")
power = len(num)
a = int(num[0])**power
b = int(num[1])**power
c = int(num[2])**power

ans = a+b+c
ans = str(ans)
if ans==num:
    print(num, "is an armstrong number")
else:
    print(num, "is not an armstrong number")

