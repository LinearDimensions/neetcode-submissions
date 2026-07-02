class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set(nums)
        count, max_c = 0,0
        for num in nums:
            while num in hs:
                count += 1
                num += 1
            else:
                max_c = max(count,max_c)
                count = 0 
        return max_c