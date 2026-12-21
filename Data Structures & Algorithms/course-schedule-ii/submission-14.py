class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        satisfies = {c: [] for c in range(numCourses)} # course -> [course1, course2] # courses it satsifies
        req_count = [0 for _ in range(numCourses)] # course -> # of requirements

        for a, b in prerequisites:
            satisfies[b].append(a)
            req_count[a] += 1

        ready = deque(c for c in range(numCourses) if req_count[c] == 0)
        order = []

        while ready:
            cur = ready.popleft()
            order.append(cur)

            for nxt in satisfies[cur]:
                req_count[nxt] -= 1
                if req_count[nxt] == 0:
                    ready.append(nxt)


        if len(order) != numCourses:
            return []

        return order