from collections import defaultdict


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        # index is frequency (0, n]
        bucket = [[] for _ in range(len(nums) + 1)]
        for item in count:
            bucket[count[item]].append(item)

        result = []
        for freq in range(len(bucket) - 1, 0, -1):
            for num in bucket[freq]:
                result.append(num)
                if len(result) == k:
                    return result
        return result
