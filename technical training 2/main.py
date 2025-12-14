import re
count = 0
pattern = re.compile("python")
matcher = pattern.finditer("This is python project. This python project lets you know how many times the word 'python' occurs in a given line. python python python")
for i in matcher:
    count+=1
    print(i.start(),"...",i.end(),"...",i.group())
print("number of occurrences : ", count)