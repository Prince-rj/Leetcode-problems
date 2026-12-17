class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        left=[1]*n
        right=[1]*n
        val=(nums[1]-nums[0])
        for i in range(1,n):
            if (nums[i]-nums[i-1])==val:
                left[i]=left[i-1]+1
            else:
                val=(nums[i]-nums[i-1])
                left[i]=2
        val=(nums[n-1]-nums[n-2])
        for i in range(n-2,-1,-1):
            if (nums[i+1]-nums[i])==val:
                right[i]=right[i+1]+1
            else:
                val=(nums[i+1]-nums[i])
                right[i]=2
        ans = max(max(left), max(right))
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    curr = 3
                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        curr += left[i - 1] - 1
                    if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
                        curr += right[i + 1] - 1
                    ans = max(ans, curr)

        return ans

