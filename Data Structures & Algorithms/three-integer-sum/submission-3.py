class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)-2):
            target = -nums[i]
            l,r = i+1, len(nums)-1
            while l<r:
                curSum = nums[l] + nums[r]
                if curSum == target and [nums[i], nums[l], nums[r]] not in res:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                elif curSum < target:
                    l += 1
                else:
                    r -= 1
            
        return res