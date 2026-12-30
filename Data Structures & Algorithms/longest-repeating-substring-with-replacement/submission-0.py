class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        longest = 0 
        left = 0

        for i in range(len(s)):
            count[s[i]] += 1
            while (i - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1
            longest = max(longest, i - left + 1)
        return longest