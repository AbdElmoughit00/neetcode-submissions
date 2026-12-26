class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        i=1
        while i <= len(nums)-1 :
            if nums[i]==nums[0]:
                return True
            else:
                nums[0]=nums[i]
            i+=1
        return False            
        