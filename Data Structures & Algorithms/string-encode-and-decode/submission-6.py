class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ''
        for s in strs:
            code += str(len(s)) + '#' + s
        return code

    def decode(self, s: str) -> List[str]:
        code = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            word_len = int(s[i:j])
            start = j + 1
            end = start + word_len
            code.append(s[j+1:j+1 + word_len])
            i = j+1 + word_len
        return code
                

