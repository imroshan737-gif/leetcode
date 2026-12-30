class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        seen = {}
        for s in arr:
            seen[s] = s not in seen

        for s in arr:
            if seen[s]:
                k -= 1
                if k == 0:
                    return s

        return ""