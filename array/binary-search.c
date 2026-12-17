int search(int* nums, int numsSize, int target) {
    int left_point = 0; //starting index
    int right_point = numsSize - 1; //ending index
    int mid = 0;
    while (left_point <= right_point){
        mid = (left_point + right_point)/2;
        if (nums[mid] == target){
            return mid;
        }
        else if (nums[mid] > target){
            right_point = mid -1;
        }
        else if (nums[mid] < target){
            left_point = mid + 1;
        }
    }
    return -1;
}