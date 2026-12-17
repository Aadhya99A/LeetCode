class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ps = 0
        ss = sum(nums)
        minval = float("inf")
        minind = 0
        for i in range(n-1):
            ps += nums[i]
            ss -= nums[i]
            hp = abs(ps//(i+1) - ss//(n-i-1))
            if hp < minval:
                minval = hp
                minind = i
        ps += nums[n-1]
        hp = abs(ps//n)
        if hp < minval:
            minval = hp
            minind = n-1

        return minind