class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = sum(nums)
        prefix = 0
        min_diff = float('inf')
        ans = 0

        for i in xrange(n - 1):
            prefix += nums[i]
            diff = abs(prefix // (i + 1) - (total - prefix) // (n - i - 1))
            if diff < min_diff:
                if diff == 0:
                    return i
                min_diff = diff
                ans = i

        if total // n < min_diff:
            return n - 1
        return ans