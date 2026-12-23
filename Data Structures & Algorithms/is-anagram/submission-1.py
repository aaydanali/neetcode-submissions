class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        temp1 = {}
        for c in s:
            if c not in temp1:
                temp1[c] = 0
            temp1[c] += 1
        temp2 = {}
        for c in t:
            if c not in temp2:
                temp2[c] = 0
            temp2[c] += 1
        return temp1 == temp2