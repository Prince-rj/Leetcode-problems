class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1=int(-1e9)
        m2=int(-1e9)
        for i in nums:
            if m1<abs(i):
                m2=m1
                m1=abs(i)
            elif m2<abs(i):
                m2=abs(i)
        # for i in nums:
        #     if m1!=i and m2<abs(i):
        #         m2=abs(i)
        # print(m1,m2)
        return int(1e5)*m1*m2
            

