class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        res = 0

        # Sum of subarray minimums (subtract from result)
        stack = []
        for i in xrange(n + 1):
            cur = nums[i] if i < n else None
            while stack and (cur is None or nums[stack[-1]] >= cur):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                res -= nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        # Sum of subarray maximums (add to result)
        stack = []
        for i in xrange(n + 1):
            cur = nums[i] if i < n else None
            while stack and (cur is None or nums[stack[-1]] <= cur):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                res += nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        return res