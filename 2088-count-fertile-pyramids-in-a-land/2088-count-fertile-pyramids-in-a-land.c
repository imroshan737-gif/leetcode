int countPyramids(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize;
    int n = gridColSize[0];
    if (m < 2 || n < 3) return 0;

    int ans = 0;
    unsigned short dp[1001];

    // Pass 1: Upright pyramids (bottom-up using L1-cached 1D rolling array)
    int* lastRow = grid[m - 1];
    for (int c = 0; c < n; ++c) {
        dp[c] = (unsigned short)lastRow[c];
    }

    for (int r = m - 2; r >= 0; --r) {
        int* curr = grid[r];
        unsigned short prevLeft = dp[0];
        dp[0] = (unsigned short)curr[0];
        for (int c = 1; c < n - 1; ++c) {
            unsigned short prevMid = dp[c];
            unsigned short prevRight = dp[c + 1];
            if (curr[c] && prevMid) {
                unsigned short mn = prevLeft < prevRight ? prevLeft : prevRight;
                unsigned short h = 1 + mn;
                dp[c] = h;
                ans += h - 1;
            } else {
                dp[c] = (unsigned short)curr[c];
            }
            prevLeft = prevMid;
        }
        dp[n - 1] = (unsigned short)curr[n - 1];
    }

    // Pass 2: Inverse pyramids (top-down reusing the exact same 2KB L1 array)
    int* firstRow = grid[0];
    for (int c = 0; c < n; ++c) {
        dp[c] = (unsigned short)firstRow[c];
    }

    for (int r = 1; r < m; ++r) {
        int* curr = grid[r];
        unsigned short prevLeft = dp[0];
        dp[0] = (unsigned short)curr[0];
        for (int c = 1; c < n - 1; ++c) {
            unsigned short prevMid = dp[c];
            unsigned short prevRight = dp[c + 1];
            if (curr[c] && prevMid) {
                unsigned short mn = prevLeft < prevRight ? prevLeft : prevRight;
                unsigned short h = 1 + mn;
                dp[c] = h;
                ans += h - 1;
            } else {
                dp[c] = (unsigned short)curr[c];
            }
            prevLeft = prevMid;
        }
        dp[n - 1] = (unsigned short)curr[n - 1];
    }

    return ans;
}