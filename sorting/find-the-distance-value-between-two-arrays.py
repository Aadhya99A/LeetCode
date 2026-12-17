class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        vals = 0
        mid = (len(arr2)-1)//2

        for i in range(len(arr1)):
            lp, rp = 0, len(arr2) - 1
            while lp <= rp:
                mid = lp + (rp-lp)//2
                if arr2[mid] < arr1[i]:
                    lp = mid + 1
                else:
                    rp = mid - 1
            ok = True
            if lp < len(arr2) and abs(arr2[lp] - arr1[i]) <= d:
                ok = False
            if rp >= 0 and abs(arr2[rp] - arr1[i]) <= d:
                ok = False
            if ok:
                vals += 1
        return vals