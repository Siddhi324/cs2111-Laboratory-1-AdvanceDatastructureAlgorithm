
import sys

# Function to find minimum key vertex
def min_key(key, in_mst, V):

    minimum = sys.maxsize
    min_index = -1

    for v in range(V):
        if not in_mst[v] and key[v] < minimum:
            minimum = key[v]
            min_index = v

    return min_index


# Prim's Algorithm
def prim_mst(graph, V):

    parent = [-1] * V
    key = [sys.maxsize] * V
    in_mst = [False] * V

    # Start from vertex 0
    key[0] = 0

    for count in range(V):

        u = min_key(key, in_mst, V)

        if u == -1:
            print("Graph is disconnected. MST cannot be formed.")
            return

        in_mst[u] = True

        # Update adjacent vertices
        for v in range(V):

            if (graph[u][v] != 0 and
                not in_mst[v] and
                graph[u][v] < key[v]):

                key[v] = graph[u][v]
                parent[v] = u

    # Display MST
    print("\nMinimum Spanning Tree (MST)")
    print("----------------------------")
    print("Edge\tWeight")

    total_cost = 0

    for i in range(1, V):

        print(f"{parent[i]} - {i}\t{graph[i][parent[i]]}")

        total_cost += graph[i][parent[i]]

    print("----------------------------")
    print("Total Minimum Cost:", total_cost)


# Main Function
def main():

    V = 5

    # Adjacency Matrix
    graph = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0]
    ]

    print("========== SMART CITY NETWORK ==========")
    print("Number of City Junctions:", V)

    print("\nAdjacency Matrix:")

    for row in graph:
        print(row)

    prim_mst(graph, V)


if __name__ == "__main__":
    main()
