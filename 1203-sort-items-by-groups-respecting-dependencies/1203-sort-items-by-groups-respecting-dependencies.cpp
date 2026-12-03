class Solution {
public:
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        for (int i = 0; i < n; ++i) {
            if (group[i] == -1) group[i] = m++;
        }

        // Count total edges to allocate flat CSR arrays (zero dynamic reallocations)
        int edgeCount = 0;
        for (const auto& b : beforeItems) edgeCount += b.size();

        vector<int> iHead(n, -1), iTo(edgeCount), iNext(edgeCount), iDeg(n, 0);
        vector<int> gHead(m, -1), gTo(edgeCount), gNext(edgeCount), gDeg(m, 0);
        int iPtr = 0, gPtr = 0;

        for (int curr = 0; curr < n; ++curr) {
            int cg = group[curr];
            for (int prev : beforeItems[curr]) {
                iTo[iPtr] = curr;
                iNext[iPtr] = iHead[prev];
                iHead[prev] = iPtr++;
                iDeg[curr]++;

                int pg = group[prev];
                if (pg != cg) {
                    gTo[gPtr] = cg;
                    gNext[gPtr] = gHead[pg];
                    gHead[pg] = gPtr++;
                    gDeg[cg]++;
                }
            }
        }

        auto topoSort = [](int count, const vector<int>& head, const vector<int>& to, const vector<int>& next, vector<int>& deg) {
            vector<int> q;
            q.reserve(count);
            for (int i = 0; i < count; ++i) {
                if (deg[i] == 0) q.push_back(i);
            }
            for (int idx = 0; idx < (int)q.size(); ++idx) {
                int u = q[idx];
                for (int e = head[u]; e != -1; e = next[e]) {
                    if (--deg[to[e]] == 0) q.push_back(to[e]);
                }
            }
            return (int)q.size() == count ? q : vector<int>{};
        };

        vector<int> itemOrder = topoSort(n, iHead, iTo, iNext, iDeg);
        if (itemOrder.empty()) return {};

        vector<int> groupOrder = topoSort(m, gHead, gTo, gNext, gDeg);
        if (groupOrder.empty()) return {};

        // Group items using flat linked-list buckets
        vector<int> bHead(m, -1), bNext(n);
        for (int i = n - 1; i >= 0; --i) {
            int item = itemOrder[i];
            int g = group[item];
            bNext[item] = bHead[g];
            bHead[g] = item;
        }

        vector<int> res;
        res.reserve(n);
        for (int g : groupOrder) {
            for (int item = bHead[g]; item != -1; item = bNext[item]) {
                res.push_back(item);
            }
        }
        return res;
    }
};