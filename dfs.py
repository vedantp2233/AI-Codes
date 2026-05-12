def dfs(graph, node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)


def bfs(graph, start):
    visited = set()
    queue = [start]

    visited.add(start)

    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)


# User input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = int(input("Enter node: "))
    neighbours = list(map(int, input(f"Enter neighbours of {node}: ").split()))
    graph[node] = neighbours

start = int(input("Enter starting node: "))

print("DFS:")
dfs(graph, start, set())

print("\nBFS:")
bfs(graph, start)