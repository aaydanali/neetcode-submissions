class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chs = set()
        left = 0
        longest = 0                         

        for i in range(len(s)):
            while s[i] in chs:
                chs.remove(s[left])
                left += 1
            chs.add(s[i])
            longest = max(longest, len(chs))

        return longest  