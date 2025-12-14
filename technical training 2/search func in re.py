'''import re
a = input("Enter string to perform match operation: ")
mtch = re.search(a, "pythonisvery")
print(mtch)
if mtch != None:
    print(mtch.start(),"...",mtch.end())
else:
    print("There is no matching at the begining level")'''

#finall() function
'''import re
mtch = re.findall('[0-5]',"abch4fkond2kmk2km5njn1nk1jkn0")
print(mtch)'''

#sub() function to substitute the value
import re
obj = re.sub('[0-9]','#',"and2njnc7jnd0njns6neo9jns3")
print(obj)