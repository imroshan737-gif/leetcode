class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        first = second = -1
        for ch in s:
            if '0' <= ch <= '9':
                d = ord(ch) - 48
                if d > first:
                    second = first
                    first = d
                elif first > d > second:
                    second = d
        return second