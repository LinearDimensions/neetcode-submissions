class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 1 
        i,j = 0,1

        if not s:
            return 0

        hs = set(s[i])
        while j<len(s):
            if s[j] not in hs:
                hs.add(s[j])
                res = max(res,len(hs))
                j += 1
            else:
                hs.discard(s[i])
                i += 1
        return res