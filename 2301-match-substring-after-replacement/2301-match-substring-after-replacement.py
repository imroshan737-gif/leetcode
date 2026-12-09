class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        # 128x128 flat ASCII lookup table (zero hashing/tuple allocation overhead)
        can = [[False] * 128 for _ in xrange(128)]
        for i in xrange(128):
            can[i][i] = True
        for old, new in mappings:
            can[ord(old)][ord(new)] = True

        s_arr = [ord(c) for c in s]
        sub_arr = [ord(c) for c in sub]
        n, m = len(s_arr), len(sub_arr)

        for i in xrange(n - m + 1):
            for j in xrange(m):
                if not can[sub_arr[j]][s_arr[i + j]]:
                    break
            else:
                return True
        return False