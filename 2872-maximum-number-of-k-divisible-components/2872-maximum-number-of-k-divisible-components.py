class Solution:
    def maxKDivisibleComponents(self, n: int, edges: List[List[int]], values: List[int], k: int) -> int:
        adj = [[] for _ in range(n)]

        for i, j in edges:
            adj[i].append(j)
            adj[j].append(i)
        
        ans = 0

        def f(x, par):
            tot = values[x]

            for i in adj[x]:
                if i != par:
                    tot += f(i, x)
            
            if tot % k == 0:
                nonlocal ans 
                ans += 1

            return tot

        f(0, -1)
        return ans