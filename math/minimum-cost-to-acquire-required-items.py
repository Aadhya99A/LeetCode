class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        minval = min(need1, need2)
        mincost = min(costBoth, cost1 + cost2)
        items = minval*mincost
        if minval != need1:
            rem1 = need1 - minval
            items += rem1*(min(costBoth, cost1))
        else:
            rem2 = need2 - minval
            items += rem2*(min(costBoth, cost2))
        return items