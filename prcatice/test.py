l1 = [1, 2, 3, 4, 5, 6]
l2 = [2, 3, 4, 6, 7, 8]

x= len(l1)
for i in range(x):
    answer = l1[i] +l2[i]

print(list(str(answer) for i in answer))