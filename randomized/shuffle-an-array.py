from random import sample
class Solution:

    def __init__(self, nums: list[int]):
        self.nums = nums

    def reset(self) -> list[int]:
        return self.nums
        

    def shuffle(self) -> list[int]:
        copy = self.nums
        dones = {}
        return sample(copy, len(copy))


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()