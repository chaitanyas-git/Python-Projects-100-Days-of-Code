#palindrome number
'''
x:int
x= input("Enter a 3 digit number : ")

if x[0] == x[2]:
    print(x, " is a palindrome number")
else:
    print(x, " is not a palindrome number")'''

class Solution:
    def isPalindrome(self, x: int) -> bool:
        self.x = x
        if x[0] == x[2]:
            return True
        else:
            return False
x = input("Enter a 3 digit number: ")
obj = Solution()
obj.isPalindrome(x)