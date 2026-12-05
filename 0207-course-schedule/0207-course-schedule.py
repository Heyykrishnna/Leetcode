class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        prem = {i:[] for i in range(numCourses)}
        
        for i, j in prerequisites:
            prem[i].append(j)
        
        vis = set()

        def f(i):
            if i in vis:
                return False
            if prem[i] == []:
                return True

            vis.add(i)
            for j in prem[i]:
                if not f(j):
                    return False
                
            vis.remove(i)
            prem[i] = []
            return True
        
        for j in range(numCourses):
            if not f(j):
                return False
        
        return True