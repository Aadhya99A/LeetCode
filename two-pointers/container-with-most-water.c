int maxArea(int* height, int heightSize) {
    int lp = 0;
    int rp = heightSize-1;
    int vall = 0;

    while (lp < rp){
        vall = fmax(vall, (rp-lp)*(fmin(height[lp], height[rp])));
        if (height[lp] < height[rp]){
            lp += 1;
        }
        else{
            rp -= 1;
        }
        int area = (rp-lp)*(fmin(height[lp], height[rp]));
    }
    return vall;
}

/*
class Solution:
    def maxArea(self, height: list[int]) -> int:
        lp, rp = 0, len(height)-1
        vall = 0
        while lp < rp:
            vall = max(vall, (rp-lp)*(min(height[lp], height[rp])))
            if height[lp] < height[rp]:
                lp += 1
            else:
                rp -= 1
            area = (rp-lp)*(min(height[lp], height[rp]))
        return vall
            

*/