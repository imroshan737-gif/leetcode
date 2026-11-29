class Solution {
public:
    vector<bool> friendRequests(int n, vector<vector<int>>& restrictions, vector<vector<int>>& requests) {
        int parent[1000];
        bitset<1000> members[1000];
        bitset<1000> enemies[1000];

        for (int i = 0; i < n; ++i) {
            parent[i] = i;
            members[i].set(i);
        }

        for (const auto& r : restrictions) {
            enemies[r[0]].set(r[1]);
            enemies[r[1]].set(r[0]);
        }

        // Iterative path halving lambda (zero recursion overhead)
        auto find = [&](int x) {
            while (parent[x] != x) {
                parent[x] = parent[parent[x]];
                x = parent[x];
            }
            return x;
        };

        vector<bool> res;
        res.reserve(requests.size());

        for (const auto& req : requests) {
            int ru = find(req[0]);
            int rv = find(req[1]);

            if (ru == rv) {
                res.push_back(true);
            } else if ((enemies[ru] & members[rv]).none()) {
                parent[rv] = ru;
                members[ru] |= members[rv];
                enemies[ru] |= enemies[rv];
                res.push_back(true);
            } else {
                res.push_back(false);
            }
        }

        return res;
    }
};