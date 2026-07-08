graph = {
    1: [2, 3],
    2: [],
    3: []
}

visited = set()

def dfs(node):

    if node in visited:
        return

    visited.add(node)

    for nei in graph[node]:
        dfs(nei)

dfs(1)