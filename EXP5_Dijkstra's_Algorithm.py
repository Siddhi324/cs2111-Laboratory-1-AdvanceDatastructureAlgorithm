
# Experiment 5
# Dijkstra's Algorithm for GPS / Weighted Graph Network

def min_distance(dist, visited, vertices):
    minimum = float('inf')
    min_index = -1

    for v in range(vertices):
        if not visited[v] and dist[v] < minimum:
            minimum = dist[v]
            min_index = v

    return min_index


def dijkstra(graph, source, vertices):

    dist = [float('inf')] * vertices
    visited = [False] * vertices
    parent = [-1] * vertices

    dist[source] = 0

    for count in range(vertices):

        u = min_distance(dist, visited, vertices)

        if u == -1:
            break

        visited[u] = True

        for v in range(vertices):

            if (not visited[v] and graph[u][v] > 0
                    and dist[u] != float('inf')
                    and dist[u] + graph[u][v] < dist[v]):

                dist[v] = dist[u] + graph[u][v]
                parent[v] = u

    return dist, parent


def print_path(parent, vertex):

    if parent[vertex] == -1:
        print(vertex, end="")
        return

    print_path(parent, parent[vertex])
    print(" ->", vertex)


def main():

    print("========== DIJKSTRA'S ALGORITHM ==========")

    vertices = int(input("Enter number of vertices: "))

    if vertices <= 0:
        print("Invalid number of vertices.")
        return

    graph = []

    print("\nEnter adjacency matrix:")
    print("Enter 0 for no edge.")

    for i in range(vertices):
        row = list(map(int, input().split()))

        if len(row) != vertices:
            print("Invalid matrix row. Enter exactly", vertices, "values.")
            return

        if any(weight < 0 for weight in row):
            print("Negative weights are not allowed.")
            return

        graph.append(row)

    source = int(input("\nEnter source vertex (0 to {}): ".format(vertices - 1)))

    if source < 0 or source >= vertices:
        print("Invalid source vertex.")
        return

    dist, parent = dijkstra(graph, source, vertices)

    print("\nShortest Paths from Source Vertex", source)
    print("---------------------------------------------")
    print("Vertex\tDistance\tShortest Path")
    print("---------------------------------------------")

    for i in range(vertices):

        if dist[i] == float('inf'):
            print("{}\t{}\t\tNo path available".format(i, "INF"))

        else:
            print("{}\t{}\t\t".format(i, dist[i]), end="")
            print_path(parent, i)
            print()

    print("---------------------------------------------")


if __name__ == "__main__":
    main()
