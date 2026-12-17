class ProductOfNumbers:

    def __init__(self):
        self.stream = list()
        self.prods = list()
        self.current = 1

    def add(self, num: int) -> None:
        self.stream.append(num)
        if num != 0:
            self.current *= num
            self.prods.append(self.current)
        else:
            self.prods.clear()
            self.current = 1
        
    def getProduct(self, k: int) -> int:
        if k > len(self.prods):
            return 0
        elif k == len(self.prods):
            return self.prods[-1]
        return int(self.prods[-1]/self.prods[len(self.prods)-1-k])


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)