class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        required_count = {c: 0 for c in range(numCourses)}
        satisfies = {c: [] for c in range(numCourses)}

        for a, b in prerequisites:
            required_count[a] += 1
            satisfies[b].append(a)
        
        order = []
        ready = deque(c for c in range(numCourses) if required_count[c] == 0)
        while ready:
            course = ready.popleft()
            order.append(course)
            for nxt in satisfies[course]:
                required_count[nxt] -= 1
                if required_count[nxt] == 0:
                    ready.append(nxt)

        
        if len(order) != numCourses:
            return []


        return order