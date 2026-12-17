int strStr(char* haystack, char* needle) {
    int nd_len = strlen(needle), hs_len = strlen(haystack);

    if (nd_len == 0){
        return 0;
    }
    if (nd_len > hs_len){
        return -1;
    }

    for (int i = 0; i <= hs_len - nd_len; i++){
        int trust = 1;
        for (int j = 0; j < nd_len; j++){
            if (haystack[i+j] != needle[j]){
                trust = 0;
                break;
            }
        }
        if (trust){
            return i;
        }
    }
    return -1;
}