class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        i = 0
        buckets = 0
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                else:
                    return -1
            else:
                i += 1
        return buckets