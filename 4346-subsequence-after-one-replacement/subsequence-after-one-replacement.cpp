class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int i = 0;
        int j = 0;
        int n = s.size();

        for(char ch : t){
            if(j < n && s[j] == ch){
                j++;
            }
            j = max(j, i + 1);
            if(i < n && s[i] == ch){
                i++;
            }
        }
        return j >= n;
    }
};