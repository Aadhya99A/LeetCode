int searchInsert(int* nums, int numsSize, int target) {
    int lp = 0, rp = numsSize -1;
    int mid;
    while (lp <= rp){
        mid = lp + (rp-lp)/2;
        if (nums[mid] == target){
            return mid;
        }
        else if (target > nums[mid]){
            lp = mid + 1;
        }
        else{
            rp = mid - 1;
        }
    }
    return lp;
}