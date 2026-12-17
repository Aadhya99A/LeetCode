void sortColors(int* nums, int numsSize) {
    int minn = -1;
    int minn_ind = 0;
    int temp = minn;
    for (int i = 0; i < numsSize; i++){
        minn = nums[i];
        minn_ind = i;
        for (int j = i+1; j < numsSize; j++){
            if (nums[j] <= minn){
                minn = nums[j];
                minn_ind = j;
            }
        }
        temp = nums[i];
        nums[i] = minn;
        nums[minn_ind] = temp;
    }
}
