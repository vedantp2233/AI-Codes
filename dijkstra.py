import heapq

def dijkstra(graph, start):

    dist = {node: float('inf') for node in graph}
    parent = {}

    dist[start] = 0

    pq = [(0, start)]

    while pq:

        current_dist, node = heapq.heappop(pq)

        for neighbour, weight in graph[node]:

            new_dist = current_dist + weight

            if new_dist < dist[neighbour]:

                dist[neighbour] = new_dist
                parent[neighbour] = node

                heapq.heappush(pq, (new_dist, neighbour))

    for node in graph:

        path = []
        current = node

        while current != start:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

        print("\nPath to", node, ":", " -> ".join(path))
        print("Distance =", dist[node])

graph = {}

n = int(input("Enter number of nodes: "))

print("Enter node names:")

for i in range(n):
    node = input()
    graph[node] = []

e = int(input("Enter number of edges: "))

print("Enter source destination weight:")

for i in range(e):

    u, v, w = input().split()

    graph[u].append((v, int(w)))
    graph[v].append((u, int(w)))

start = input("Enter starting node: ")

dijkstra(graph, start)