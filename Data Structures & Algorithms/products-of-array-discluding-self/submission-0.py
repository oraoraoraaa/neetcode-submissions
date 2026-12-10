class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix, suffix = [1] * len(nums), [1] * len(nums)
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]
            suffix[len(nums) - i - 1] = suffix[len(nums) - i] * nums[len(nums) - i]
        return [prefix[i] * suffix[i] for i in range(len(nums))]
