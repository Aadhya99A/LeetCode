from math import sqrt
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        n = c
        if n < 2:
            return True
        
        factors = {}
        
        while n % 2 == 0:
            factors[2] = factors.get(2, 0) + 1
            n //= 2
            
        divisor = 3
        while divisor * divisor <= n:
            while n % divisor == 0:
                factors[divisor] = factors.get(divisor, 0) + 1
                n //= divisor
            divisor += 2
            
        if n > 1:
            factors[n] = 1
            
        for i in factors.keys():
            if i%4 == 3 and factors[i]%2 == 1:
                return False

        return True