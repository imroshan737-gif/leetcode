class Solution {
public:
    long long appealSum(const string& s) {
        int last[26];
        for (int i = 0; i < 26; ++i) last[i] = -1;

        long long cur = 0, total = 0;
        int n = s.size();
        for (int i = 0; i < n; ++i) {
            int c = s[i] - 'a';
            cur += i - last[c];
            total += cur;
            last[c] = i;
        }
        return total;
    }
};