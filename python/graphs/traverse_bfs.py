import sys

def bfs(graph, start):
    #visited = set()
    queue = [start]
    #visited.add(start)
    visited = [start]

    while queue:
        vertex = queue.pop(0)
        print(vertex, end=' ')

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

    print("\nBFS traversal completed.\n")
    print(graph)

if __name__ == "__main__":
    # Example usage:
    graph = {
        '1': ['2', '3'],
        '2': ['1', '4', '5'],
        '3': ['1', '6'],
        '4': ['2'],
        '5': ['2'],
        '6': ['3']
    }
    start_vertex = sys.argv[1] if len(sys.argv) > 1 else '1'
    bfs(graph, start_vertex)