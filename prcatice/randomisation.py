'''decision = random.randint(0,1)
if decision == 1:
    print("Heads")
else:
    print("Tails")'''
import random

name = input("Enter the names seperated by comma : ")
namelist = name.split(',')
ranName = random.choice(namelist)
print(namelist)
print(ranName)
