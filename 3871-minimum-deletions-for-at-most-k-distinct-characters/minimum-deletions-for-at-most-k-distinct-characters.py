class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            if i not in d:
                d[i]=0
            d[i]+=1
        distinct=len(d)
        if distinct-k<0: return 0 
        nums=[]
        for key,val in d.items():
            nums.append(val)
        nums.sort()
        to_del=distinct-k
        ans=0
        for i in range(to_del):
            ans+=nums[i]
        return ans

        

