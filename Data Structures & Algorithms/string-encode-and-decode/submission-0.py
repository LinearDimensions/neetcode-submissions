class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append(',')
        res.append('#')
        res.extend(strs)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        szs = []
        res = []
        i = 0
        while s[i] != '#':
            j = i
            while s[j] != ',':
                j += 1
            szs.append(int(s[i:j]))
            i = j+1

        i += 1
        for sz in szs:
            j = i + sz
            res.append(s[i:j])
            i = j
        return res