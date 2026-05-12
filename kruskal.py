def find(parent, x):
    while parent[x] != x:
        x = parent[x]
    return x

def kruskal(vertices, edges):
    # Sort edges by weight
    edges.sort(key=lambda x: x[2])
    parent = {}

    # Initially every vertex is its own parent
    for v in vertices:
        parent[v] = v
    total_cost = 0

    print("\nEdges in MST:")

    for u, v, w in edges:
        root_u = find(parent, u)
        root_v = find(parent, v)

        # If no cycle
        if root_u != root_v:
            print(u, "-", v, "=", w)
            total_cost += w

            # Union
            parent[root_v] = root_u
    print("Total Cost:", total_cost)

# Input
n = int(input("Enter number of vertices: "))
vertices = []
print("Enter vertices:")
for i in range(n):
    vertices.append(input())

e = int(input("Enter number of edges: "))
edges = []
print("Enter edge details (u v weight):")
for i in range(e):
    u, v, w = input().split()
    edges.append((u, v, int(w)))

# Call function
kruskal(vertices, edges)