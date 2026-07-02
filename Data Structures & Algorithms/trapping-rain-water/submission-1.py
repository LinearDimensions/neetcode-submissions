class Solution:
    def trap(self, height: List[int]) -> int:
        ## Two Pointer
        l,r = 0, len(height)-1
        max_l, max_r = height[l], height[r]

        res = 0 
        while l<r:
            if max_l<=max_r:
                l += 1
                max_l = max(height[l], max_l)
                res += max_l - height[l]
            else:
                r -= 1
                max_r = max(height[r], max_r)
                res += max_r - height[r]

        return res

        # ## Precomputing Array 
        # pref_max = [0]
        # post_max = [0]
        # for i in range(len(height)):
        #     pref_max.append(max(pref_max[-1], height[i]))
        #     post_max.append(max(post_max[-1], height[len(height)-i-1]))
        
        # water = 0
        # for i,h in enumerate(height):
        #     water += min(pref_max[i+1], post_max[-1-i]) - h

        # return water