class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters=list(hamsters)
        dp=[[None]*2 for _ in range(len(hamsters))]
        def help(i,prev):
            if i>=len(hamsters): return 0
            if dp[i][prev] is not None: return dp[i][prev]
            if hamsters[i]==".": 
                dp[i][prev]= help(i+1,False)
                return dp[i][prev]
            if prev:
                    dp[i][prev]= help(i+1,False)
                    return dp[i][prev]
            
            op1=1e9; op2=1e9
            #place at left
            if i-1>=0 and hamsters[i-1]=='.': 
                op1=1+help(i+1,False)

            #place at right
            if i+1<len(hamsters) and hamsters[i+1]=='.': 
                op2=1+help(i+2,True)
            
            dp[i][prev] =min(op1,op2)
            return dp[i][prev]
        val= help(0,False)
        if val>=1e9: return -1
        return val

            
            
            