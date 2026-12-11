class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0
        for num in nums:
            if num - 1 not in num_set:
                curr = num
                count = 0
                while curr in num_set:
                    count += 1
                    curr += 1
                    longest = max(longest, count)
        return longest
