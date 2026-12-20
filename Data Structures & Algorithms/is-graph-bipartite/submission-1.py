class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        UNASSIGNED = -1
        GROUP_1 = 0
        GROUP_2 = 1
        group_assigned = [UNASSIGNED for _ in range(len(graph))]

        def dfs(node, group):
            group_assigned[node] = group
            for nxt in graph[node]:
                if group_assigned[nxt] == UNASSIGNED:
                    if not dfs(nxt, GROUP_1 if group_assigned[node] == GROUP_2 else GROUP_2):
                        return False
                elif group_assigned[nxt] == group_assigned[node]:
                    return False
            
            return True

        for start in range(len(graph)):
            if group_assigned[start] == UNASSIGNED:
                if not dfs(start, GROUP_1):
                    return False
        
        return True
