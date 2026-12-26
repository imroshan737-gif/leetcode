class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        uint64_t lo = 0, hi = 0; // 128-bit register mask for bulbs 1..100
        for (int b : bulbs) {
            if (b < 64) lo ^= (1ULL << b);
            else hi ^= (1ULL << (b - 64));
        }

        vector<int> ans;
        while (lo) {
            int bit = __builtin_ctzll(lo);
            ans.push_back(bit);
            lo &= lo - 1;
        }
        while (hi) {
            int bit = __builtin_ctzll(hi);
            ans.push_back(bit + 64);
            hi &= hi - 1;
        }
        return ans;
    }
};