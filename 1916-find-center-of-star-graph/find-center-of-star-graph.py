class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}
        for i in edges:
            if i[0] not in d:
                d[i[0]]=0
            d[i[0]]+=1
            if i[1] not in d:
                d[i[1]]=0
            d[i[1]]+=1
        m=0
        ans=-1
        for i,j in d.items():
            if j>m:
                m=j
                ans=i
        return ans
            