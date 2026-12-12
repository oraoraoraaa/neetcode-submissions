class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr = []
        longest = 0
        for ch in s:
            try:
                idx = curr.index(ch)
                curr = curr[idx + 1 :]
            except ValueError:
                longest = max(longest, len(curr) + 1)
            curr.append(ch)
        return longest