class Solution:
    def isPalindrome(self, s: str) -> bool:
        front = 0
        

        newStr = [i for i in s if i.isalnum()]
        back = len(newStr) - 1
        print(newStr)
        while front < back:
            print(front)
            if (newStr[front].lower() == newStr[back].lower()):
                pass
            else:
                return False
            
            front += 1
            back -= 1


        return True