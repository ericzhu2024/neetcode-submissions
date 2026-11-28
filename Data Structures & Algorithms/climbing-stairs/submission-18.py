class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {1: 1, 2: 2}
        def dp(num):
            if num in memo:
                return memo[num]
            memo[num] = dp(num - 1) + dp(num - 2)
            return memo[num]
        return dp(n)
