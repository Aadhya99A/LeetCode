from statistics import median as med
class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        mid = int(med(nums))
        k = 0
        for i in nums:
            k += abs(i - mid)
        return k