
# Kruskal's Algorithm for Minimum Spanning Tree

# Make-Set Operation
def make_set(V):

    parent = list(range(V))
    rank = [0] * V

    return parent, rank


# Find-Set Operation with Path Compression
def find_set(parent, x):

    if parent[x] != x:
        parent[x] = find_set(parent, parent[x])

    return parent[x]


# Union Operation using Union by Rank
def union_set(parent, rank, x, y):

    xroot = find_set(parent, x)
    yroot = find_set(parent, y)

    if xroot == yroot:
        return False

    if rank[xroot] < rank[yroot]:
        parent[xroot] = yroot

    elif rank[xroot] > rank[yroot]:
        parent[yroot] = xroot

    else:
        parent[yroot] = xroot
        rank[xroot] += 1

    return True


# Kruskal's Algorithm
def kruskal_mst(V, edges):

    mst = []
    total_weight = 0

    parent, rank = make_set(V)

    # Sort edges in ascending order
    edges = sorted(edges, key=lambda edge: edge[2])

    # Select minimum weight edges
    for u, v, weight in edges:

        if union_set(parent, rank, u, v):

            mst.append((u, v, weight))
            total_weight += weight

            if len(mst) == V - 1:
                break

    # Display MST
    print("\nEdges in Minimum Spanning Tree:")
    print("--------------------------------")

    for u, v, weight in mst:
        print(f"{u} -- {v} == {weight}")

    print("--------------------------------")

    if len(mst) == V - 1:
        print("Total Weight of MST:", total_weight)
    else:
        print("Graph is disconnected.")
        print("Minimum Spanning Forest Weight:", total_weight)


# Main Function
def main():

    print("========== KRUSKAL'S ALGORITHM ==========")

    V = int(input("Enter number of vertices: "))
    E = int(input("Enter number of edges: "))

    if V <= 0 or E < 0:
        print("Invalid graph size.")
        return

    edges = []

    print("\nEnter edges (u v weight):")

    for i in range(E):

        u, v, weight = map(int, input().split())

        if not (0 <= u < V and 0 <= v < V):
            print("Invalid vertex number.")
            return

        if u == v:
            print("Self-loops are not allowed.")
            return

        edges.append((u, v, weight))

    # Call Kruskal's Algorithm
    kruskal_mst(V, edges)


# Program Execution
if __name__ == "__main__":
    main()
