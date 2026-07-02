class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num,0) + 1
        
        freq = [[] for i in range(len(nums)+1)]
        for num,cnt in count.items():
            freq[cnt] += [num]
        
        res = []
        for i in range(len(freq)-1,0,-1):
            res += freq[i]
            if len(res) == k:
                return res