class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int m = land.size(), n = land[0].size();
        vector<vector<int>> ans;

        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (land[r][c] == 1 && (r == 0 || land[r - 1][c] == 0) && (c == 0 || land[r][c - 1] == 0)) {
                    int r2 = r, c2 = c;
                    while (c2 + 1 < n && land[r][c2 + 1] == 1) ++c2;
                    while (r2 + 1 < m && land[r2 + 1][c] == 1) ++r2;
                    ans.push_back({r, c, r2, c2});
                    c = c2; // skip the rest of this rectangle on the current row
                }
            }
        }
        return ans;
    }
};