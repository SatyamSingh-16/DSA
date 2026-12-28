class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i = 0
        while i < len(nums):
            if nums[i] >=1 and nums[i] <= len(nums):
                idx = nums[i] - 1
                if nums[i] != nums[idx]:
                    nums[idx],nums[i] = nums[i],nums[idx]
                else:
                    i += 1
            else:
                i += 1

        for i in range(len(nums)):
            if nums[i] != i +1:
                return i+1
            
        return len(nums) +1