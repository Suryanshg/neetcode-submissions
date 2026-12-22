class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        UNASSIGNED = 0
        GROUP_1 = 1
        GROUP_2 = 2

        group_assignment = [UNASSIGNED for _ in range(len(graph))]

        def dfs(node, group):
            group_assignment[node] = group

            for nxt in graph[node]:
                if group_assignment[nxt] == UNASSIGNED:
                    if not dfs(nxt, GROUP_1 if group_assignment[node] == GROUP_2 else GROUP_2):
                        return False
                elif group_assignment[nxt] == group_assignment[node]:
                    return False
            return True

        for start in range(len(graph)):
            if group_assignment[start] == UNASSIGNED:
                if not dfs(start, GROUP_1):
                    return False
        
        return True
