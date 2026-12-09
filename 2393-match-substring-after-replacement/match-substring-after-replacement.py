class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d={}
        for i in mappings:
            if i[0] not in d:
                d[i[0]]=set()
            d[i[0]].add(i[1])


        i=0
        j=0
        while i<len(s) and j<len(sub):
            x=i
            while x<len(s) and j<len(sub):
                if ord(s[x])==ord(sub[j]):
                    x+=1
                    j+=1
                elif sub[j] in d and s[x] in d[sub[j]]:
                        x+=1
                        j+=1
                else: break
            if j==len(sub): return True
            else: j=0
            i+=1
        return False
                