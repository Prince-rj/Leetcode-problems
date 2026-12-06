class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        # Step 2: Find the starting node
        # An Eulerian path must start at a node where out_degree - in_degree == 1
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
        
        # Step 3: Post-order DFS (Hierholzer's Algorithm)
        path = []
        
        def dfs(curr):
            # Consume edges while they exist
            while adj[curr]:
                next_node = adj[curr].pop()
                dfs(next_node)
            # Append to path when no more outgoing edges exist
            path.append(curr)
            
        dfs(start_node)

        # Step 4: Reconstruct pairs from the reversed path
        path.reverse()
        return [[path[i], path[i+1]] for i in range(len(path) - 1)]