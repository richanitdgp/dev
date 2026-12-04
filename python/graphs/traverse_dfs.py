import sys

# Using deque which is more efficient for popping from the stack, it scales better for larger graphs.
# pop() in deque is O(1) time complexity, while pop() in list is O(n) time complexity.
from collections import deque

def dfs(graph, root):
    # Initialize visited as a set with root node since lookup in a set is O(1) time complexity, 
    # which is more efficient than lookup in a list of visited nodes O(n).
    visited = {root}
    stack = deque([root])
    dfs_order_list = []

    while stack:
        current_node = stack.pop()
        dfs_order_list.append(current_node)

        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return dfs_order_list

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
    dfs_order_list = dfs(graph, start_vertex)
    print ("DFS Order of traversal starting from vertex", start_vertex, ":", dfs_order_list)