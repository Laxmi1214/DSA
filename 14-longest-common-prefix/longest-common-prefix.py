class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        
        strs.sort()
        sb = ""

        s1 = strs[0]
        s2 = strs[-1]

        for i in range(0, len(s1)):
            if s1[i] == s2[i]:
                sb += "".join(s1[i])
            else:
                break

        return sb