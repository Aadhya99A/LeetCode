class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        vals = []
        n = len(nums)
        for i in range(l, r+1):
            window = i
            for j in range(0, n-window+1):
                summed = sum(nums[j:window+j])
                if summed > 0:
                    vals.append(summed)
        if not vals:
            return -1
        return min(vals)