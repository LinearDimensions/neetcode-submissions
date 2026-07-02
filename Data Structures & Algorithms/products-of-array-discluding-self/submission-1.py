class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1]
        pref_i = [1]
        for num in nums:
            pref.append(num * pref[-1])
        for num in nums[::-1]:
            pref_i.append(num*pref_i[-1])
        
        res = []
        for i in range(1, len(nums)+1):
            res.append(pref[i-1] * pref_i[-1-i])
        return res