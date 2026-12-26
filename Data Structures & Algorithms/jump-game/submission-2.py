class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reachable = [False] * (len(nums))
        reachable[0] = True

        for i in range(len(nums)):
            jump = nums[i]
            if reachable[i]:
                for j in range(1, jump+1):
                    if (i + j) < len(nums):
                        reachable[i + j] = True

        return reachable[-1]