class Solution:
    def isAlnum(self, ch: str) -> bool:
        return "0" <= ch <= "9" or "A" <= ch <= "Z" or "a" <= ch <= "z"

    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
            while left < right and not self.isAlnum(s[left]):
                left += 1
            while left < right and not self.isAlnum(s[right]):
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True