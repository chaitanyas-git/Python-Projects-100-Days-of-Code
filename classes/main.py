#classes [ eg of single inheritance and obj and classes]

class AA:
    x=10
    def test(self):
        print("Hi")

obj = AA() #obj is the object reference variable here. And 'AA()' is where we are refering to the class AA
obj.test() #calling the test() fn created in class AA / AA() is the obje t in the above line
AA().test() # alternating way of calling the class

class BB (AA): #Inheriting the class AA in class BB
    def testBB(self):
        print("X = ",self.x) # calling the 'x' variable created in class AA in this fn created in class BB


objBB= BB() #name of the object here is objBB and referring the class BB here
objBB.testBB() #calling the testBB fn from objBB

'''Using different names

class animal:
    x=10
    def test(self):
        print("HI")

class tiger(animal):
    def test2(self):
        print("X == ",self.x)

A= animal()
A.test()
B= tiger()
B.test2()'''

