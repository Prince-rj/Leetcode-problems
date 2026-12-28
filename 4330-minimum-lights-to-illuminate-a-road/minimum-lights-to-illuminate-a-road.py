class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        left = [None] * n
        right = [None] * n

        # Left-to-right pass
        prev = -1
        for i in range(n):
            if lights[i] != 0:
                prev = max(prev - 1, lights[i])
            else:
                prev -= 1
            if prev >= 0:
                left[i] = 1

        # Right-to-left pass
        prev = -1
        for i in range(n - 1, -1, -1):
            if lights[i] != 0:
                prev = max(prev - 1, lights[i])
            else:
                prev -= 1
            if prev >= 0:
                right[i] = 1

        # Greedy pass to count additional bulbs
        ans = 0
        i = 0
        while i < n:
            if left[i] == 1 or right[i] == 1:
                i += 1
            else:
                # Place a bulb at min(n - 1, i + 1) to cover i, i + 1, and i + 2
                ans += 1
                i += 3

        return ans
