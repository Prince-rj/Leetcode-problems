class Solution:
    def stableMountains(self, height: List[int], threshold: int) -> List[int]:
        prev=-1
        ans=[]
        for i in range(len(height)):
            if prev>threshold:
                ans.append(i)
            prev=height[i]
        return ans
