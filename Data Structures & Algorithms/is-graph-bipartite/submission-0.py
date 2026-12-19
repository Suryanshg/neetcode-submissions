class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        GROUP_1 = 0
        GROUP_2 = 1
        UNASSIGNED = -1

        group = [UNASSIGNED for _ in range(len(graph))]
        
        def dfs(node, assignment):
            group[node] = assignment

            for nxt in graph[node]:
                if group[nxt] == UNASSIGNED:
                    if not dfs(nxt, GROUP_1 if assignment == GROUP_2 else GROUP_2):
                        return False
                elif group[node] == group[nxt]:
                    return False
        
            return True
                

        for start in range(len(graph)):
            if group[start] == UNASSIGNED:
                if not dfs(start, GROUP_1):
                    return False

        return True


        
