class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        for ch in s:
            if ch in closeToOpen.values():
                stack.append(ch)
            elif ch in closeToOpen and len(stack) == 0:
                return False
            elif ch in closeToOpen:
                x = stack.pop(-1)
                if closeToOpen[ch] != x:
                    return False
        return len(stack) == 0
