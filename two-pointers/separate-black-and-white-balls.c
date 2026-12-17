long long minimumSteps(char* s) {
    long long ones = 0;
    long long ans = 0;

    for (int i = 0; i < strlen(s); i++){
        if (s[i] == '1'){
            ones++;
        }
        else{
            ans += ones;
        }
    }
    return ans;
}
/*
ones = 0
        ans = 0
        for i in range(0, len(s)):
            if s[i] == "1":
                ones += 1
            else:
                ans += ones
        return ans
*/