class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area_max = 0
        l,r = 0, len(heights)-1

        while l < r:
            area_cur = min(heights[l], heights[r]) * (r-l)
            area_max = max(area_cur, area_max)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return area_max
            