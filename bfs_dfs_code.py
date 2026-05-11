from collections import deque

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1, 5],
    5: [2, 4]
}


def dfs(u, visited):
    visited.add(u)
    print(u, end=" ")

    for v in graph[u]:
        if v not in visited:
            dfs(v, visited)


def bfs(start):
    visited = set()
    q = deque([start])

    visited.add(start)

    while q:
        u = q.popleft()
        print(u, end=" ")

        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                q.append(v)


def main():

    print("DFS Traversal:")
    visited = set()
    dfs(0, visited)

    print("\n")

    print("BFS Traversal:")
    bfs(0)

    print("\n")


if __name__ == "__main__":
    main()
