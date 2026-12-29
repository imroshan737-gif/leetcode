class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        if not edges:
            score.sort()
            return sum((i + 1) * s for i, s in enumerate(score))

        # Precompute prerequisite bitmask for each node
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        # Precompute node bit values to avoid repeated shifts inside the inner loop
        bits = [1 << i for i in xrange(n)]

        for mask in xrange(full_mask):
            base = dp[mask]
            if base == -1:
                continue

            # 1-based position of the next node to place
            pos = bin(mask).count('1') + 1

            # Only iterate over nodes not yet in mask whose prerequisites are all satisfied
            rem = full_mask ^ mask
            while rem:
                lsb = rem & -rem
                u = lsb.bit_length() - 1
                rem ^= lsb
                if (prereq[u] & mask) == prereq[u]:
                    nxt = mask | lsb
                    val = base + score[u] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[full_mask]