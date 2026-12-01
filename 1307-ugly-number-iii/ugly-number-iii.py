class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # 8 -> 4+2+1-1-0-0-0
        lcm_ab = math.lcm(a, b)
        lcm_ac = math.lcm(a, c)
        lcm_bc = math.lcm(b, c)
        lcm_abc = math.lcm(lcm_ab, c)

        def help(x):
            numUN=x//a+x//b+x//c-(x//lcm_ab+x//lcm_ac+x//lcm_bc-x//lcm_abc)
            return numUN

        # 4 is repeated 6/2,6/3,6/4
        i=n
        j=n*min(a,min(b,c))
        while i<j:
            mid=i+(j-i)//2
            v=help(mid)
            # print(v,mid)
            if v==n:
                if mid%a!=0 and mid%b!=0 and mid%c!=0: j=mid-1
                else: return mid
            elif v<n:
                i=mid+1
            else:
                j=mid-1
        return i