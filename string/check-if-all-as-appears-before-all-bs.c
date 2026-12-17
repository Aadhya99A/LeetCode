bool checkString(char* s) {
    int leng = strlen(s);
    for (int i = 0; i < leng-1; i++){
        if (s[i] == 'b' && s[i+1] == 'a'){
            return false;
        }
    }
    return true;
}