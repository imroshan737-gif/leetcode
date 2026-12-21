class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        seen = set()

        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            # Bit-packed integer state avoids tuple allocation & keeps memory minimal
            state = ((i * 41 + j) << 11) | (diff + 1000)
            if state in seen:
                return False
            seen.add(state)

            # Parse 1..3 consecutive digits in s1 when s1 is not ahead
            if diff <= 0 and i < n and s1[i] < 'a':
                num = 0
                for k in xrange(i, min(i + 3, n)):
                    c = s1[k]
                    if c >= 'a':
                        break
                    num = num * 10 + (ord(c) - 48)
                    if dfs(k + 1, j, diff + num):
                        return True
                return False

            # Parse 1..3 consecutive digits in s2 when s2 is not ahead
            if diff >= 0 and j < m and s2[j] < 'a':
                num = 0
                for k in xrange(j, min(j + 3, m)):
                    c = s2[k]
                    if c >= 'a':
                        break
                    num = num * 10 + (ord(c) - 48)
                    if dfs(i, k + 1, diff - num):
                        return True
                return False

            # Consume a letter against the other string's wildcard balance
            if diff > 0:
                if j < m and dfs(i, j + 1, diff - 1):
                    return True
            elif diff < 0:
                if i < n and dfs(i + 1, j, diff + 1):
                    return True
            else:
                if i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                    return True

            return False

        return dfs(0, 0, 0)