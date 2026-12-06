from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        adj = defaultdict(list)
        deg = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = pairs[0][0]
        for u, d in deg.iteritems():
            if d == 1:
                start = u
                break

        stack = [start]
        path = []
        while stack:
            u = stack[-1]
            if adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in xrange(len(path) - 1)]