import sys

# Using deque which is more efficient for popping from the left side of the queue, it scales better for larger graphs.
# popleft() in deque is O(1) time complexity, while pop(0) in list is O(n) time complexity.
from collections import deque

def bfs(graph, root):
    # Initialize visited as a set with root node since lookup in a set is O(1) time complexity, 
    # which is more efficient than lookup in a list of visited nodes O(n).
    visited = {root}
    queue = deque([root])
    bfs_order_list = []

    while queue:
        current_node = queue.popleft()
        bfs_order_list.append(current_node)

        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return bfs_order_list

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
    bfs_order_list = bfs(graph, start_vertex)
    print("BFS Order of traversal starting from vertex", start_vertex, ":", bfs_order_list)