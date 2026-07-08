from collections import deque

graph = {
    1: [2, 3],
    2: [],
    3: []
}

queue = deque([1])
visited = set()

while queue:

    node = queue.popleft()

    if node in visited:
        continue

    visited.add(node)

    for nei in graph[node]:
        queue.append(nei)