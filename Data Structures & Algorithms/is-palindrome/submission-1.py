class Solution:
    def isAlpha(self, ch: str) -> bool:
        if "0" <= ch <= "9" or "a" <= ch <= "z":
            return True
        return False

    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        s_lower = s.lower()
        while left < right:
            while not self.isAlpha(s_lower[left]) and left < right:
                left += 1
            while not self.isAlpha(s_lower[right]) and left < right:
                right -= 1
            if s_lower[left] != s_lower[right]:
                return False
            left += 1
            right -= 1
        return True
