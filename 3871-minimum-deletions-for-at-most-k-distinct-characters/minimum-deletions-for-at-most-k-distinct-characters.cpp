class Solution {
public:
    int minDeletion(string s, int k) {
        vector<int> freq(26, 0);
        for (char ch : s){
            freq[ch - 'a']++;
        }

        vector<int> counts;
        for(int x : freq){
            if(x > 0){
                counts.push_back(x);
            }
        }
        sort(counts.begin(), counts.end());

        int remove = max(0, (int)counts.size() - k);

        int ans = 0;

        for(int i = 0; i < remove; i++){
            ans += counts[i];
        }
        
        return ans;
    }
};