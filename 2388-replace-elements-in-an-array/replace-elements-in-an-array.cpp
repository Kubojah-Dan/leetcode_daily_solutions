class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        vector<int> result;
        int n = nums.size();
        unordered_map<int, int> pos;
        pos.reserve(nums.size());

        for (int i = 0; i < static_cast<int>(nums.size()); ++i){
            pos[nums[i]] = i;
        }

        for(auto& op : operations){
            int old_val = op[0];
            int new_val = op[1];

            int idx = pos[old_val];
            nums[idx] = new_val;

            pos.erase(old_val);
            pos[new_val] = idx;
        }
        return nums;
    }
};