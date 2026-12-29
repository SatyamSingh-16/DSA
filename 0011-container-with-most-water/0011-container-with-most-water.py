class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        n = len(height)
        l = 0
        r = n-1
        maxArea = 0
        while l < r:
            maxH = min(height[l],height[r])
            width = r-l
            maxArea = max(maxArea, width * maxH)

            if height[l] < height[r]:
                l +=1
            else:
                r -= 1

        return maxArea
