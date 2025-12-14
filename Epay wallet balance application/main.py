'''EPay Wallet is a wallet application using which users can pay various bills.
Users can make payments only if they have enough wallet balance.
There are two kinds of users – User and PremiumUser. PremiumUser gets reward points for every payment.
Implement the classes based on the class diagram and description given below.'''

'''using if else to run the program'''
class user:
    ID = ""
    def getid(self):
        print("ID : ",self.ID)
    def setid(self, id):
        self.ID = id


    UserName = ""
    def getUserName(self):
        print("User Name : ",self.UserName)
    def setUserName(self,UN):
        self.UserName = UN

    EmailID = ""
    def getEmail(self):
        print("Email ID : ",self.EmailID)
    def setEmail(self,E):
        self.EmailID = E

    WalletBalance = ""
    def getWB(self):
        print("Wallet Balance : ",self.WalletBalance)
    def setWB(self,WB):
        self.WalletBalance = WB

    BillAmount = ""
    def makepayment(self):
        if(WB>10000):
            self.BillAmount = BA
            print("Bill Amount : ", self.BillAmount)
            self.WalletBalance = self.WalletBalance - self.BillAmount
            print("Current Wallet balance : ",self.WalletBalance)
        else:
            print("Insufficient Balance")



class premiumuser(user):
    rewardpoints = 0

    def reward(self, WB):
        if (WB > 10000):
            self.rewardpoints = BA * 0.01
            print("Reward points : ", self.rewardpoints)
        else:
            print("Recharge your wallet")




obj = user()
obj2 = premiumuser()
id = int(input("Enter Your ID : "))
UN = input("Enter Your Name : ")
E = input("Enter your Email ID : ")
WB = int(input("Enter Your Wallet Balance : "))
BA = int(input("Enter your Bill Amount : "))
#obj.makepayment()

ID = [1,2,3,4,5,6,7,8,9]
if id in ID:
    obj.setid(id)
    obj.getid()

    obj.setUserName(UN)
    obj.getUserName()

    obj.setEmail(E)
    obj.getEmail()

    obj.setWB(WB)
    obj.getWB()

    obj.makepayment()

else:
    obj.setid(id)
    obj.getid()

    obj.setUserName(UN)
    obj.getUserName()

    obj.setEmail(E)
    obj.getEmail()

    obj.setWB(WB)
    obj.getWB()

    obj.makepayment()

    obj2.reward(WB)


