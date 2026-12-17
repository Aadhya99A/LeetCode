class Solution:
    def isInc(self, arr):
        for i in range(1, len(arr)):
            if arr[i-1] >= arr[i]:
                return False
        return True
        
        
    def isDec(self, arr):
        for i in range(1, len(arr)):
            if arr[i-1] <= arr[i]:
                return False
        return True
        
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        decval, incval = 0, 0
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                subby = nums[i:j+1]
                lsb = len(subby)
                if self.isInc(subby) and lsb > incval:
                    incval = lsb
                elif self.isDec(subby) and lsb > decval:
                    decval = lsb
        return max(incval, decval)