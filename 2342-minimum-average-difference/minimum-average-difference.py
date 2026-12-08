class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        l=[0]*len(nums)
        r=[0]*len(nums)
        s=0
        s2=0
        n=len(nums)
        for i in range(len(nums)):
            s+=nums[i]
            l[i]=s//(i+1)
            if i!=0: r[n-i-1]=s2//(i)
            s2+=nums[n-i-1]
        print(l,r)
        ans=1e9
        val=-1
        for i in range(n):
            if abs(l[i]-r[i])<ans:
                ans=abs(l[i]-r[i])
                val=i
        return val


