class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        edges = {i:[] for i in range(n+1)}

        for u, v, w in times:
            edges[u].append((v, w))

        minheap = [(0, k)]
        vis = set()
        ans = 0

        while minheap:
            w1, n1 = heapq.heappop(minheap)
            if n1 in vis:
                continue

            vis.add(n1)
            ans = max(ans, w1) 

            for n2, w2 in edges[n1]:
                if n2 not in vis:
                    heapq.heappush(minheap, (w1 + w2, n2)) 

        if len(vis) == n:
            return ans
        return -1