class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        ans = 2
        no_rep = 1       # longest non-decreasing ending at i with 0 replacements
        prev_no_rep = 0  # value of no_rep at i - 1
        rep_past = 1     # longest non-decreasing ending at i with replacement used at < i

        for i in xrange(1, n):
            cur = nums[i]
            prev = nums[i - 1]

            # 1. Replace nums[i] itself to extend the 0-replacement run ending at i - 1
            rep_here = no_rep + 1

            # 2. Replacement happened earlier: extend from i - 1, OR replace i - 1 to bridge i - 2 -> i
            next_rep_past = rep_past + 1 if cur >= prev else 1
            if i >= 2 and cur >= nums[i - 2]:
                bridge = prev_no_rep + 2
                if bridge > next_rep_past:
                    next_rep_past = bridge

            # 3. 0 replacements up to i; if there's an element before this streak (i >= next_no_rep), we can replace it!
            next_no_rep = no_rep + 1 if cur >= prev else 1
            if i >= next_no_rep and next_no_rep + 1 > next_rep_past:
                next_rep_past = next_no_rep + 1

            if rep_here > ans:
                ans = rep_here
            if next_rep_past > ans:
                ans = next_rep_past

            prev_no_rep = no_rep
            no_rep = next_no_rep
            rep_past = next_rep_past

        return ans