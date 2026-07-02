class Solution:
    def trap(self, height: List[int]) -> int:
        pref_max = [0]
        post_max = [0]
        for i in range(len(height)):
            pref_max.append(max(pref_max[-1], height[i]))
            post_max.append(max(post_max[-1], height[len(height)-i-1]))
        
        water = 0
        for i,h in enumerate(height):
            water += min(pref_max[i+1], post_max[-1-i]) - h

        return water