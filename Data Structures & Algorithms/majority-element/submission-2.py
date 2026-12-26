from typing import List

class Solution:
    def occurence(self, nums: List[int], x: int) -> int:
        c = 0

        for i in nums:
            if i == x:
                c += 1

        return c

    def majorityElement(self, nums: List[int]) -> int:
        if max(nums)==min(nums):
            return max(nums)
        a = nums[0]

        for i in nums:
            if self.occurence(nums, i) > self.occurence(nums, a):
                a = i

        return a