'''A bank wants to conduct examination for recruitment. You need to develop an application for
the applicants to submit their details by implementing the clases based on the class diagram and
description given below'''

'''Using two classes'''

class applicant:
    name = ""
    def getname(self):
        print(self.name)
    def setname(self,n):
        if(validate().valName(n)):
            self.name = n


    jobprofile = ""
    def getjobprofile(self):
        print(self.jobprofile)
    def setjobprofile(self,jp):
        if(validate().valJP(jp)):
            self.jobprofile = jp


    age = ""
    def getage(self):
        print(self.age)
    def setage(self,a):
        if(validate().valAge(a)):
            self.age = a



class validate(applicant):
    def valName(self, n):
        if n.isalpha():
            return self.name
        else:
            return False

    def valJP(self, jp):
        JP = ["Associate", "Clerk", "Executive", "Officer"]
        if jp in JP:
            return self.jobprofile
        else:
            return False

    def valAge(self, a):
        if a>17 and a<31:
            return self.age
            print("Age : ", self.age)
        else:
            return False

obj = applicant()
n = input("Enter your name : ")
jp = input("Enter your JobProfile : ")
a = int(input("Enter your Age : "))


check = obj.setname(n)
if check == True:
    obj.getname()
    print("Name Submitted successfully")
else:
    print("InvalidNameException")


check  = obj.setjobprofile(jp)
if check == True:
    obj.getjobprofile()
    print("Job profile submitted successfully")
else:
    print("InvalidJobProfileException")


check = obj.setage(a)
if check == True:
    obj.getage()
    print("Age submitted successfully")
else:
    print("InvalidAgeException")


