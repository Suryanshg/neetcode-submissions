class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # course -> [c1, c2, ..] Maps to list of courses it was a req of
        satisfies = {c: [] for c in range(numCourses)}

        # course -> count Counts how many reqs left to take this course
        req_count = [0 for c in range(numCourses)]

        for a, b in prerequisites:
            satisfies[b].append(a)
            req_count[a] += 1

        ready = deque(c for c in range(numCourses) if req_count[c] == 0)
        order = []

        while ready:
            course = ready.popleft()
            order.append(course)
            for nxt in satisfies[course]:
                req_count[nxt] -= 1
                if req_count[nxt] == 0:
                    ready.append(nxt)

        if len(order) != numCourses:
            return []


        return order 
