class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            if i not in d:
                d[i]=0
            d[i]+=1
        ans=[]
        for k,v in d.items():
            if v%2!=0:
                ans.append(k)
        ans.sort()
        return ans
                