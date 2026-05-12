import heapq
def prim(graph, start):
    visited = set()
    min_heap = [(0, start)]
    total_cost = 0
    print("\nMinimum Spanning Tree:\n")

    while min_heap:
        weight, node = heapq.heappop(min_heap)
        if node not in visited:
            visited.add(node)
            total_cost += weight

            print(node, "-> Weight:", weight)

            for neighbor, w in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (w, neighbor))

    print("\nTotal Cost of MST:", total_cost)

graph = {}

vertices = input("Enter vertices separated by space: ").split()

for v in vertices:
    graph[v] = []

e = int(input("Enter number of edges: "))

print("\nEnter edges in format: vertex1 vertex2 weight")

for i in range(e):
    u, v, w = input().split()
    w = int(w)

    graph[u].append((v, w))
    graph[v].append((u, w))   

start = input("\nEnter starting vertex: ")

prim(graph, start)