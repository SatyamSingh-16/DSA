import heapq
class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()

        for i in range(len(nums)):
            if k > 0:
                if nums[i] < 0:
                    nums[i] = -nums[i]
                    k -= 1
                
        heapq.heapify(nums)
        while k > 0:
            mi = heapq.heappop(nums)
            mi = - mi
            heapq.heappush(nums,mi)
            k -= 1
            
        return sum(nums)