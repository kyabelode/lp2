import heapq


def selection_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def prim(graph, start):
    visited = set([start])
    mst = []
    pq = []

    for neighbor, weight in graph[start]:
        heapq.heappush(pq, (weight, start, neighbor))

    while pq:
        weight, u, v = heapq.heappop(pq)

        if v not in visited:
            visited.add(v)
            mst.append((u, v, weight))

            for neighbor, w in graph[v]:
                if neighbor not in visited:
                    heapq.heappush(pq, (w, v, neighbor))

    return mst


while True:
    print("\n1. Selection Sort")
    print("2. Prim's Algorithm")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        arr = list(map(int, input("Enter numbers: ").split()))
        print(selection_sort(arr))

    elif choice == 2:
        graph = {}

        n = int(input("Enter number of vertices: "))

        vertices = []
        for i in range(n):
            v = input()
            vertices.append(v)
            graph[v] = []

        e = int(input("Enter number of edges: "))

        for _ in range(e):
            u, v, w = input().split()
            w = int(w)

            graph[u].append((v, w))
            graph[v].append((u, w))

        start = input("Enter starting vertex: ")

        mst = prim(graph, start)

        for u, v, w in mst:
            print(u, v, w)

    elif choice == 3:
        break

    else:
        print("Invalid choice")


# example input for prims
''' 
option
2
vertices
4
A
B
C
D
edges
5
A B 2
A C 3
B C 1
B D 1
C D 4
start vertex
A
'''

# example input for selection sort
'''
1
64 25 12 22 11
'''
