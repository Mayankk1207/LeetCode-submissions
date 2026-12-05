class Solution:

    def resultingString(self, s: str) -> str:
        stc = []
    
        def cir(stc,x):
            if abs(ord(stc[-1])-ord(x)) == 1 or abs(ord(stc[-1])-ord(x)) == 25:
                return True
            return False

        for x in s:
            if stc and cir(stc,x):
                stc.pop()
            else:
                stc.append(x)
        return "".join(stc)
        