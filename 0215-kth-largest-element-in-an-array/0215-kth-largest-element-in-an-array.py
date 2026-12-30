import heapq
class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums) - k
        heapq.heapify(nums)

        while n > 0:
            heapq.heappop(nums)
            n -= 1
        return nums[0]
