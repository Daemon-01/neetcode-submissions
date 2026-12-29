class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n = len(s)
        dp = [False] * n
        dp[0] = True
        window = 0

        for des in range(1, n):
            left = des - maxJump
            right = des - minJump

            if right >= 0:
                window += dp[right]
            if left - 1 >= 0:
                window -= int(dp[left - 1])
            
            dp[des] = s[des] == "0" and window > 0
        
        return dp[-1]
