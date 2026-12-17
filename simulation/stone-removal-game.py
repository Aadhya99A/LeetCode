class Solution:
    def canAliceWin(self, n: int) -> bool:
        val = n
        take = 10
        truth = 1
        while val >= take:
            val -= take
            take -= 1
            truth *= -1
        if truth == -1:
            return True
        return False