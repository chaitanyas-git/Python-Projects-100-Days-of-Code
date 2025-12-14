#factorial of any number

n = int(input("Enter a number to get its factorial : "))
ans = 1
for i in range(1,n+1):
    ans = ans*i
    print(i)
print(ans)