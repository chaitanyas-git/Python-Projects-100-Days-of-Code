'''The Point class is used for representing a point with two coordinates.
Implement the class Point based on the class diagram and description given below.'''

import math
class point:
    Xcoordinate = 0
    Ycoordinate = 0
    x1coordinate = 0
    y1coordinate = 0
    x2coordinate = 0
    y2coordinate = 0
    def setx1cord(self,x1cord):
        self.x1coordinate = x1cord
    def getx1cord(self):
        return self.x1coordinate

    def sety1cord(self,y1cord):
        self.y1coordinate = y1cord
    def gety1cord(self):
        return self.y1coordinate

    def setx2cord(self,x2cord):
        self.x2coordinate = x2cord
    def getx2cord(self):
        return self.x2coordinate

    def sety2cord(self,y2cord):
        self.y2coordinate = y2cord
    def gety2cord(self):
        return self.y2coordinate
    dist1 = 0
    def setdistP1(self):
        self.dist1 = math.sqrt(((self.x1coordinate - self.Xcoordinate)**2) + ((self.y1coordinate - self.Ycoordinate)**2))
    def getdistP1(self):
        print("The distance of P1 from origin is : ", round(self.dist1,2))

    dist2 = 0
    def setdistP2(self):
        self.dist2 = math.sqrt(((self.x2coordinate - self.Xcoordinate)**2) + ((self.y2coordinate - self.Ycoordinate)**2))
    def getdistP2(self):
        print("The distance of P2 from origin is : ", round(self.dist2,2))

    P1toP2dist = 0
    def setp1top2(self):
        self.P1toP2dist = math.sqrt(((self.x2coordinate - self.x1coordinate)**2) + ((self.y2coordinate - self.y1coordinate)**2))
    def getp1top2(self):
        print("The point to point distance is : ", round(self.P1toP2dist,2))

class Run(point):
    x1cord = ""
    y1cord = ""
    x2cord = ""
    y2cord = ""
    def inputs(self):
        self.x1cord = int(input("Enter the X1 co-ord : "))
        self.y1cord = int(input("Enter the Y1 co-ord : "))
        self.x2cord = int(input("Enter the X2 co-ord : "))
        self.y2cord = int(input("Enter the Y2 co-ord : "))

    def run(self):
        obj = point()
        obj.setx1cord(self.x1cord)
        obj.getx1cord()
        obj.sety1cord(self.y1cord)
        obj.gety1cord()
        obj.setx2cord(self.x2cord)
        obj.getx2cord()
        obj.sety2cord(self.y2cord)
        obj.gety2cord()
        obj.setdistP1()
        obj.getdistP1()
        obj.setdistP2()
        obj.getdistP2()
        obj.setp1top2()
        obj.getp1top2()

obj1 = Run()
obj1.inputs()
obj1.run()



