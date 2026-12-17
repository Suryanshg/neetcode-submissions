class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Kahn's algorithm
        dep_count = {c: 0 for c in range(numCourses)}
        satisfies = {c: [] for c in range(numCourses)}
        dependency = {c: [] for c in range(numCourses)}
        for a, b in prerequisites:
            dependency[a].append(b)
            satisfies[b].append(a)
            dep_count[a] += 1
        
        order = []

        ready = deque(c for c in dependency if dep_count[c] == 0)
        while ready:
            course = ready.popleft()
            order.append(course)
            for nxt in satisfies[course]:
                dep_count[nxt] -= 1
                if dep_count[nxt] == 0:
                    ready.append(nxt)

        if len(order) != numCourses:
            return []
        return order