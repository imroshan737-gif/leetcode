class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        int pos[1000001];
        for (int i = 0; i < (int)nums.size(); ++i) {
            pos[nums[i]] = i;
        }
        for (const auto& op : operations) {
            int idx = pos[op[0]];
            nums[idx] = op[1];
            pos[op[1]] = idx;
        }
        return nums;
    }
};