class Solution:
    l1 = list()
    l2 = list()
    answer = 0
    def addTwoNumbers(self, l1, l2) :
        self.l1 = l1
        self.l2 = l2
        print(l1[1])
        print(l2)

    def sum(self):

        self.answer = list(self.l1) + list(self.l2)
        print(self.answer)

l1 = list(input("Enter the numbers : "))
l2 = list(input("Enter the numbers : "))
sol = Solution()
sol.addTwoNumbers(l1,l2)
sol.sum()



