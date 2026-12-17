class Solution:
    def Read(self, arr: list[int]) -> int:
        val = 0
        fp = len(arr) - 1
        for i in range(len(arr)):
            val += (arr[fp])*(-2)**(i)
            fp -= 1
        return val

    def Write(self, n: int) -> list[int]:
        if n == 0:
            return [0]
        
        res = []
        while n != 0:
            rem = n % -2
            n = n // -2
            
            if rem < 0:
                rem += 2
                n += 1
                
            res.append(rem)
            
        return res[::-1]


    def addNegabinary(self, arr1: list[int], arr2: list[int]) -> list[int]:
        val = self.Read(arr1) + self.Read(arr2)
        return self.Write(val)