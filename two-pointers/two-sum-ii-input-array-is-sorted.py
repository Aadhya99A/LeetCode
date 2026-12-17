class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        lp, rp = 0, len(numbers) - 1
        while lp < rp:
            s = numbers[lp] + numbers[rp]
            if s == target:
                return [lp+1, rp+1]
            elif s < target:
                lp += 1
            else:
                rp -= 1