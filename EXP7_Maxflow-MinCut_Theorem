
# Experiment 7
# Maximum Flow and Minimum Cut
# Using Ford-Fulkerson / Edmonds-Karp Algorithm

from collections import deque


# BFS to find an augmenting path
def bfs(residual, source, sink, parent):

    vertices = len(residual)

    visited = [False] * vertices
    queue = deque([source])

    visited[source] = True
    parent[source] = -1

    while queue:

        u = queue.popleft()

        for v in range(vertices):

            if not visited[v] and residual[u][v] > 0:

                queue.append(v)
                visited[v] = True
                parent[v] = u

    return visited[sink]


# Edmonds-Karp Maximum Flow Algorithm
def edmonds_karp(graph, source, sink):

    vertices = len(graph)

    residual = [row[:] for row in graph]

    parent = [-1] * vertices
    max_flow = 0

    while bfs(residual, source, sink, parent):

        path_flow = float('inf')
        v = sink

        # Find bottleneck capacity
        while v != source:

            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u

        # Update residual capacities
        v = sink

        while v != source:

            u = parent[v]

            residual[u][v] -= path_flow
            residual[v][u] += path_flow

            v = u

        max_flow += path_flow

    return max_flow, residual


# Find Minimum Cut
def find_minimum_cut(graph, residual, source):

    vertices = len(graph)

    visited = [False] * vertices
    queue = deque([source])

    visited[source] = True

    while queue:

        u = queue.popleft()

        for v in range(vertices):

            if not visited[v] and residual[u][v] > 0:

                visited[v] = True
                queue.append(v)

    print("\nMinimum Cut Edges:")
    cut_capacity = 0

    for u in range(vertices):
        for v in range(vertices):

            if visited[u] and not visited[v] and graph[u][v] > 0:

                print("{} -> {} : Capacity {}".format(
                    u, v, graph[u][v]))

                cut_capacity += graph[u][v]

    print("Minimum Cut Capacity:", cut_capacity)


# Main Function
def main():

    print("====== MAXIMUM FLOW AND MINIMUM CUT ======")

    vertices = int(input("Enter number of vertices: "))

    if vertices <= 1:
        print("Invalid number of vertices.")
        return

    graph = []

    print("\nEnter capacity matrix:")

    for i in range(vertices):

        row = list(map(int, input().split()))

        if len(row) != vertices:
            print("Invalid matrix row.")
            return

        if any(capacity < 0 for capacity in row):
            print("Capacities cannot be negative.")
            return

        graph.append(row)

    source, sink = map(
        int, input("\nEnter source and sink: ").split()
    )

    if not (0 <= source < vertices and 0 <= sink < vertices):
        print("Invalid source or sink.")
        return

    if source == sink:
        print("Source and sink must be different.")
        return

    max_flow, residual = edmonds_karp(
        graph, source, sink
    )

    print("\nMaximum Flow =", int(max_flow))

    find_minimum_cut(graph, residual, source)


if __name__ == "__main__":
    main()
