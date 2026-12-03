class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        pre_map = defaultdict(list)
        for a, b in prerequisites:
            pre_map[a].append(b)

        NOT_VISITED = 0
        VISITING = 1
        VISITED = 2

        status = [NOT_VISITED for _ in range(numCourses)]

        order = []

        def dfs(course):
            if status[course] == VISITING:
                return False
            
            if status[course] == VISITED:
                return True

            status[course] = VISITING
            reqs = pre_map[course]
            for r in reqs:
                if not dfs(r):
                    return False

            status[course] = VISITED
            order.append(course)

            return True

        
        for course in range(numCourses):
            if not dfs(course):
                return []
        

        return order