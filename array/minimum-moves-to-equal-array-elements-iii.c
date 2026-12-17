int minMoves(int* nums, int numsSize){
    int max = nums[0];
    for (int i = 0; i < numsSize; i++){
        if (nums[i] > max){
            max = nums[i];
        }
    }
    int summ = 0;
    for (int j = 0; j < numsSize; j++){
        int difference = max - nums[j];
        summ += difference;
    }
    return summ;
}