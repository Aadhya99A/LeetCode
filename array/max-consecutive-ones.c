int findMaxConsecutiveOnes(int* nums, int numsSize) {
    int t_max = 0;
    int lmax = 0;
    for (int i = 0; i < numsSize; i++){
        if (lmax > t_max){
            t_max = lmax;
        }
        if (nums[i] == 1){
            lmax += 1;
        }
        else{
            lmax = 0; 
        }
    }
    if (lmax > t_max){
        t_max = lmax;
    }
    return t_max;
}