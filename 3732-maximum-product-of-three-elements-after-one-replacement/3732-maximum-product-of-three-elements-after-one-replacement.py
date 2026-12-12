class Solution(object):
    def maxProduct(self, nums):
        m1 = m2 = 0
        for x in nums:
            if x < 0:
                x = -x
            if x > m1:
                m2 = m1
                m1 = x
            elif x > m2:
                m2 = x
        return m1 * m2 * 100000