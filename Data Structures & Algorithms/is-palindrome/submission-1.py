import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) == 1:
            return True

        canon = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
        
        left = 0
        right = len(canon) - 1

        while left < right:
            if canon[left] == canon[right]:
                left += 1
                right -= 1
            else:
                return False

        return True