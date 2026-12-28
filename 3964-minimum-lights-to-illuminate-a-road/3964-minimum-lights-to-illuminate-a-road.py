class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                left = i - v
                if left < 0:
                    left = 0
                right = i + v + 1
                if right > n:
                    right = n
                diff[left] += 1
                diff[right] -= 1

        ans = 0
        cover = 0
        i = 0
        while i < n:
            cover += diff[i]
            if cover == 0:
                ans += 1
                # Place bulb at i + 1 to cover [i, i + 1, i + 2]
                # Advance cover across the skipped indices i + 1 and i + 2
                if i + 1 < n:
                    cover += diff[i + 1]
                if i + 2 < n:
                    cover += diff[i + 2]
                i += 3
            else:
                i += 1

        return ans