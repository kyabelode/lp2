def is_safe(v, graph, color, c):
    for i in range(len(graph)):
        if graph[v][i] == 1 and color[i] == c:
            return False
    return True


def solve(graph, color, v, m):
    if v == len(graph):
        return True

    for c in range(1, m + 1):
        if is_safe(v, graph, color, c):
            color[v] = c

            if solve(graph, color, v + 1, m):
                return True

            color[v] = 0

    return False


n = int(input("Enter number of vertices: "))

graph = []
print("Enter adjacency matrix:")
for _ in range(n):
    graph.append(list(map(int, input().split())))

for m in range(1, n + 1):
    color = [0] * n

    if solve(graph, color, 0, m):
        print("\nChromatic Number =", m)

        print("Color Assignment:")
        for i in range(n):
            print("Vertex", i, "-> Color", color[i])

        break


'''
3
0 1 1
1 0 1
1 1 0
'''
