class Solution {
public:
    string resultingString(string s) {
        int top = -1;
        for (char c : s) {
            if (top >= 0) {
                int diff = abs(s[top] - c);
                if (diff == 1 || diff == 25) {
                    --top;
                    continue;
                }
            }
            s[++top] = c;
        }
        s.resize(top + 1);
        return s;
    }
};