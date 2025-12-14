'''NESTVALLEY homestay provides convenient and comfort stay for visitors.
The resort wants to automate its billing process. Homestay has three different types of rooms
"Standard", "Deluxe" and "Cottage". They provide accommodation for minimum one day and maximum of 15 days.'''

import random


class RoomDetails:
    Billid = 100
    customerName = ""
    typeofroom = ""
    NoofExtra : int
    NoofDays : int

    def setbillid(self,BI):
        self.Billid = BI
    def getbillid(self):
        self.Billid = self.Billid+1
        print("Bill ID : ", self.Billid)

    def setCustomerName(self, CN):
        self.customerName = CN
    def getCustomerName(self):
        print("Name : ", self.customerName)


    def setTypeofroom(self,TR):
        self.typeofroom = TR
    def getTypeofroom(self):
        tr = ["Standard", "Deluxe", "Cottage"]
        if self.typeofroom in tr:
            print("Type of Room : ", self.typeofroom)
        else:
            print("Enter valid Room Type")



    def setExtraPerson(self,EP):
        self.NoofExtra = EP
    def getExtraPerson(self):
        if self.NoofExtra <=2:
            print("No. of Extra persons : ", self.NoofExtra)
        else:
            print("More than 2 Persons not allowed")


    def setDays(self,DS):
        self.NoofDays = DS
    def getDays(self):
        if self.NoofDays >=1 and self.NoofDays <=15:
            print("No. of Days :  ", self.NoofDays)
        else:
            print("Maximum no. of days are 15")




class Bill(RoomDetails):
    Tax = 0.12
    ExtraPerson = 500
    FoodCharge = 800
    Roomfare : int

    def RoomType(self, TR):
        if TR == "Standard":
            self.Roomfare = 2500
        elif TR == "Deluxe":
            self.Roomfare = 3500
        elif TR == "Cottage":
            self.Roomfare = 5500


    TotalBill: float
    def CalculateBill(self, DS, EP):
        self.TotalBill = (DS*self.Roomfare) + (DS*self.FoodCharge) + (EP*self.ExtraPerson)
        self.TotalBill = self.TotalBill + (self.Tax*self.TotalBill)
        print("Total Bill : ", self.TotalBill)


class Run(Bill):
    BI = 100
    CN = ""
    TR = ""
    EP = ""
    DS = ""
    def inputs(self):
        self.CN = input("Enter Name : ")
        self.TR = input("Enter Type of room (Standard, Deluxe, Cottage) : ")
        self.EP = int(input("EnTer No. of Extra persons : "))
        self.DS = int(input("Enter No. of Days : "))

    def run(self):
        obj1 = RoomDetails()
        obj2 = Bill()

        obj1.setbillid(self.BI)
        obj1.getbillid()
        obj1.setCustomerName(self.CN)
        obj1.getCustomerName()
        obj1.setTypeofroom(self.TR)
        obj1.getTypeofroom()
        obj1.setExtraPerson(self.EP)
        obj1.getExtraPerson()
        obj1.setDays(self.DS)
        obj1.getDays()
        obj2.RoomType(self.TR)
        obj2.CalculateBill(self.DS, self.EP)

obj = Run()
obj.inputs()
obj.run()


