
from collections import deque


# Step 1: BFS to Find Augmenting Path
def bfs(rGraph, s, t, parent):
    visited = [False] * len(rGraph)
    queue = deque([s])

    visited[s] = True
    parent[s] = -1

    while queue:
        u = queue.popleft()

        for v in range(len(rGraph)):
            if not visited[v] and rGraph[u][v] > 0:
                queue.append(v)
                parent[v] = u
                visited[v] = True

    return visited[t]


# Step 2: Edmonds-Karp Algorithm
def edmondsKarp(graph, s, t):
    n = len(graph)

    # Create residual graph
    rGraph = [row[:] for row in graph]

    parent = [-1] * n
    maxFlow = 0

    # Find augmenting paths using BFS
    while bfs(rGraph, s, t, parent):

        pathFlow = float('inf')
        v = t

        # Find minimum capacity in the path
        while v != s:
            u = parent[v]
            pathFlow = min(pathFlow, rGraph[u][v])
            v = u

        # Update residual capacities
        v = t

        while v != s:
            u = parent[v]
            rGraph[u][v] -= pathFlow
            rGraph[v][u] += pathFlow
            v = u

        maxFlow += pathFlow

    return maxFlow


# Step 3: Main Function
def main():
    vertices = int(input("Enter number of nodes: "))

    print("Enter oxygen capacity matrix:")
    graph = []

    for i in range(vertices):
        row = list(map(int, input().split()))
        graph.append(row)

    s, t = map(int, input("Enter source and sink: ").split())

    # Calculate maximum flow
    maxFlow = edmondsKarp(graph, s, t)

    print("Maximum Oxygen Flow =", maxFlow)


# Program Execution
if __name__ == "__main__":
    main()
