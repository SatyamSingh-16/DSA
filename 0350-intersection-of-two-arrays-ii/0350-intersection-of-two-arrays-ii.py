class Solution(object):
    def intersect(self, nums1, nums2):

        freq = {}
        ans = []

        for num in nums1:
            freq[num] = freq.get(num, 0) + 1

        for num in nums2:
            if freq.get(num, 0) > 0:
                ans.append(num)
                freq[num] -= 1

        return ans