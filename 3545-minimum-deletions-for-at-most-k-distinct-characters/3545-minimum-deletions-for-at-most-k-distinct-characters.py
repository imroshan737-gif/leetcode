class Solution(object):
    def minDeletion(self, s, k):
        freq = {}
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1

        extra = len(freq) - k
        if extra <= 0:
            return 0

        counts = sorted(freq.values())
        return sum(counts[:extra])