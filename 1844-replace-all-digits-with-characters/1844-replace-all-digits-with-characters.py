class Solution:
    def replaceDigits(self, s: str) -> str:
        def sft(c,x):
            return chr(ord(c) + int(x))
        stc = []

        for x in s:
            if x.isalpha():
                stc.append(x)
            else:
                stc.append(sft(stc[-1],x))
        return "".join(stc)
