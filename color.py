n = int(input("Enter number of vertices: "))
graph = []
print("Enter adjacency matrix:")

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)


m = int(input("Enter number of colors: "))
color = [0] * n

# Check if color can be assigned
def isSafe(node, col):
    for k in range(n):
        if graph[node][k] == 1 and color[k] == col:
            return False
    return True

# Backtracking function
def solve(node):
    # All vertices colored
    if node == n:
        print("Solution:", color)
        return True
    # Try all colors
    for col in range(1, m + 1):
        if isSafe(node, col):
            color[node] = col
            if solve(node + 1):
                return True
            # Backtrack
            color[node] = 0
    return False
# Run
if not solve(0):
    print("No solution found")