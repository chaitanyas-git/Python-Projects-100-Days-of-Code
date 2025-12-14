'''import re
a = input("Enter string to perform match operation: ")
mtch = re.match(a, "python is very important")
print(mtch)
if mtch != None:
    print("Match found at begining level")
    print(mtch.start(),"...",mtch.end())
else:
    print("There is no matching at the begining level")
'''
# using fullmatch() function
import re
a = input("Enter string to perform match operation: ")
mtch = re.fullmatch(a, "pythonisvery")
print(mtch)
if mtch != None:
    print("Match found at begining level")
    print(mtch.start(),"...",mtch.end())
else:
    print("There is no matching at the begining level")