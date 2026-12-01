import heapq
from collections import defaultdict

class Solution:
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        graph = defaultdict(list)

        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))

        pq = [(-1, start_node)]
        prob = [0] * n
        prob[start_node] = 1

        while pq:
            p, node = heapq.heappop(pq)
            p = -p

            if node == end_node:
                return p

            if p < prob[node]:
                continue

            for nei, w in graph[node]:
                new_p = p * w
                if new_p > prob[nei]:
                    prob[nei] = new_p
                    heapq.heappush(pq, (-new_p, nei))

        return 0