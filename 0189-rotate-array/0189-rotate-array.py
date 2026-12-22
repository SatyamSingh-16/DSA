class Solution(object):
    def reverse_range(self,nums, left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]

            left += 1
            right -= 1


    def rotate(self,nums, k):
        if not nums:
            return

        n = len(nums)
        k %= n

        if k == 0:
            return

        self.reverse_range(nums, 0, n - 1)
        self.reverse_range(nums, 0, k - 1)
        self.reverse_range(nums, k, n - 1)