class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        freq = {}

        for num in nums:
            freq[num] = freq.get(num,0) + 1
        
        result = sorted(freq, key=lambda x: freq[x], reverse=True)[:k]

        return result