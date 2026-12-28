class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = ""
        for ch in s:
            if ch.isalnum():
                text += ch.lower()

        i = 0
        j = len(text) - 1
        while i < len(text):
            if text[i] != text[j]:
                return False
            i += 1
            j -= 1
        return True