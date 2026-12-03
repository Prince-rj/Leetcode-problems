class Solution:
    def binaryGap(self, n: int) -> int:
        cnt=0
        m=0
        flag=False
        for i in range(32):
            bit=n>>i&1
            if flag==False:
                if bit==0: continue
                else: flag=True
            elif bit==1:
                m=max(m,cnt+1)
                cnt=0
            else: cnt+=1
        return m
