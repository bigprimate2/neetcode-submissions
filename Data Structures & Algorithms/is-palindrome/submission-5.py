class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        ls = s.lower()
        left = 0
        right = len(s) -1
        print(ls)
        while left < right:
            while ls[left] not in "abcdefghijklmnopqrstuvwxyz0123456789":
                left += 1
                if left > right:
                    return True
            while ls[right] not in "abcdefghijklmnopqrstuvwxyz0123456789":
                right -= 1
            if ls[left] != ls[right]:
                return False
            right -= 1
            left += 1
        return True
            

            
            
