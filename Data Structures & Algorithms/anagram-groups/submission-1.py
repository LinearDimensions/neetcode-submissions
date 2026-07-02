class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ret = {}
        for strg in strs:
            str_list = [0] * 26
            for c in strg:
                str_list[ord(c)-97] += 1
            str_tuple = tuple(str_list)
            ret[str_tuple] = ret.get(str_tuple,[]) + [strg]
        return list(ret.values())