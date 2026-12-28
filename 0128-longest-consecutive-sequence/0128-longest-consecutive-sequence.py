class Solution(object):
    def longestConsecutive(self, nums):
        num_set = set(nums)
        maxl = 0

        for num in num_set:

            if num - 1 not in num_set:

                curr = num
                curr_len = 1

                while curr + 1 in num_set:
                    curr += 1
                    curr_len += 1

                maxl = max(maxl, curr_len)

        return maxl