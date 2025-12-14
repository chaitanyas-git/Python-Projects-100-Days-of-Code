'''A bank wants to conduct examination for recruitment. You need to develop an application for
the applicants to submit their details by implementing the clases based on the class diagram and
description given below'''

'''Using just one class'''

class applicant:
    name = ""
    def getname(self):
        print(self.name)
    def setname(self,n):
        self.name = n

    jobprofile = ""
    def getjobprofile(self):
        print(self.jobprofile)
    def setjobprofile(self,jp):
        self.jobprofile = jp

    age = ""
    def getage(self):
        print(self.age)
    def setage(self,a):
        self.age = a

    def validateName(self):
        if n.isalpha():
            print("Name : ", self.name)
        else:
            print("Invalid name")

    def validateJobProfile(self):
        JobProfiles = ["Associate","Clerk","Executive","Officer"]
        if jp in JobProfiles:
            print("Job Profile : ", self.jobprofile)
        else:
            print("Invalid Job Profile")

    def validateAge(self):
        if a > 17 and a<31:
            print("Age : ", self.age)
        else:
            print("Invalid age")


obj1 = applicant()
n = input("Enter your name : ")
obj1.setname(n)

jp = input("Enter your job profile : ")
obj1.setjobprofile(jp)

a = int(input("Enter your age : "))
obj1.setage(a)

obj1.validateName()
#obj1.getname()
obj1.validateJobProfile()
#obj1.getjobprofile()
obj1.validateAge()
#obj1.getage()


