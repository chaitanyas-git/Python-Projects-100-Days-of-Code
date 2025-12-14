# write a code for n = n+1
# using for loop
'''n = int(input("enter the value of n : "))
ans = 0
for i in range(1, n+1):
    ans = ans+i
    print(i)
print(ans)'''



#using while loop
n = int(input("enter the value of n : "))
ans = 0
i = 0
while(i<n):
    i = i+1
    ans = ans+i
    print(i)
print(ans)