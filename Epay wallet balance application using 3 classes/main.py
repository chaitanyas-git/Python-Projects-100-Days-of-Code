'''EPay Wallet is a wallet application using which users can pay various bills.
Users can make payments only if they have enough wallet balance.
There are two kinds of users – User and PremiumUser. PremiumUser gets reward points for every payment.
Implement the classes based on the class diagram and description given below.'''

'''using 3 classes, one of which is  to check if its a premium user or not'''
class user:
    ID = ""
    def getid(self):
        print("ID : ",self.ID)
    def setid(self, id):
        self.ID = id
        #if id in range(0, 10):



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

    WalletBalance = 0
    def getWB(self):
        print("Wallet Balance : ",self.WalletBalance)
    def setWB(self,WB):
        self.WalletBalance = int(WB)

    CurrentBalance: int
    BillAmount:int
    def makepayment(self,BillAmount):
        if(0<(self.WalletBalance - BillAmount) ):
            print("Bill Amount : ", BillAmount)
            self.WalletBalance = self.WalletBalance - BillAmount
            print("Current Wallet balance : ", self.WalletBalance)
        else:
            print("Insufficient Balance")



class premiumuser(user):
    rewardpoints = 0

    def reward(self, WB,BA):
        if (WB > 100):
            perc = 0.01
            self.rewardpoints = BA*perc
            print("Reward points : ", self.rewardpoints)
        else:
            print("Recharge your wallet")

class check(premiumuser):
    obj1 = user()
    obj2 = premiumuser()
    id = ""
    UN = ""
    E = ""
    WB = ""
    BA = ""
    def inputs(self):
        self.id = int(input("Enter Your ID : "))
        self.UN = input("Enter Your Name : ")
        self.E = input("Enter your Email ID : ")
        self.WB = int(input("Enter Your Wallet Balance : "))
        self.BA = int(input("Enter your Bill Amount : "))

    def run(self):
        obj1 = user()
        obj2 = premiumuser()
        if self.id in range(0, 10):
            obj1.setid(self.id)
            obj1.getid()

            obj1.setUserName(self.UN)
            obj1.getUserName()

            obj1.setEmail(self.E)
            obj1.getEmail()

            obj1.setWB(self.WB)
            obj1.getWB()

            obj1.makepayment(self.BA)
        else:
            obj2.setid(self.id)
            obj2.getid()

            obj2.setUserName(self.UN)
            obj2.getUserName()

            obj2.setEmail(self.E)
            obj2.getEmail()

            obj2.setWB(self.WB)
            obj2.getWB()

            obj2.makepayment(self.BA)

            obj2.reward(self.WB,self.BA)



obj = check()
obj.inputs()
obj.run()


