class Solution:
    def findMin(self, nums: list[int]) -> int:
        lo = 0
        hi = len(nums) - 1

        while lo < hi:
            mid = lo + (hi - lo) // 2
            # sorted
            if nums[lo] <= nums[mid] <= nums[hi]:
                break
            # deflection on the left of mid or is mid
            elif nums[lo] >= nums[hi] >= nums[mid]:
                hi = mid
            # deflection on the right of mid
            else:
                lo = mid + 1
        return nums[lo]
