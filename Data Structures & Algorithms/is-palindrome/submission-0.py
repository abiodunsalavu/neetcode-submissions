class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = s.lower()
        left = 0
        right = len(s) - 1
        while left < right:
            if string[left].isalnum() == False:
                left += 1
                continue
            if string[right].isalnum() == False:
                right -= 1 
                continue  
            if string[left] == string[right]:
                left += 1
                right -= 1 
            else:
                return False
        return True 


