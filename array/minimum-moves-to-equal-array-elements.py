class Solution:
    def minMoves(self, nums: list[int]) -> int:
        minn = min(nums)
        dec = 0
        for i in nums:
            dec += abs(minn-i)
        return dec