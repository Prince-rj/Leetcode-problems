class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d=[None]*101
        for i in bulbs:
            if d[i] is None:
                d[i]=0
            d[i]+=1
        ans=[]
        for i in range(len(d)):
            k=i
            v=d[i]
            if v is not None and v%2!=0:
                ans.append(k)
        return ans
                