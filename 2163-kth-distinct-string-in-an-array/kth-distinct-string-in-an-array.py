class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        v=k
        for i in arr:
            if i not in d:
                d[i]=0
            d[i]+=1
        for i in arr:
            if d[i]==1:
                if k==1: return i
                if k==0: return ""
                k-=1
        return ""
                

        
        print(d,v)
        if k-1>len(d): return ""
        return d[k-1]
        
