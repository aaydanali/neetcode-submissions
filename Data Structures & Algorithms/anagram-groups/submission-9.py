class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = defaultdict(list)
        for s in strs:
            letters = [0] * 26
            for c in s:
                num = ord(c) - ord("a")
                letters[num] += 1
            count[tuple(letters)].append(s)
        return list(count.values())