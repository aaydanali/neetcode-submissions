class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        for ch in s:
            if ch in closeToOpen and len(stack) == 0:
                return False
            elif ch in closeToOpen:
                if closeToOpen[ch] != stack.pop(-1):
                    return False
            else:
                stack.append(ch)
        return len(stack) == 0
