from collections import deque, defaultdict

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        
        for neighbor in sorted(graph[node]):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def main():
    graph = defaultdict(list)

   
    graph['A'] = ['B', 'D']
    graph['B'] = ['C', 'E']
    graph['C'] = ['G', 'E']
    graph['D'] = ['F']
    graph['F'] = ['A', 'E']
    graph['G'] = ['E']
    graph['E'] = []

    start_node = 'A'
    traversal = bfs(graph, start_node)

    print("BFS Traversal Order:")
    print(" -> ".join(traversal))

    
    with open("bfs_results.txt", "w") as f:
        f.write("BFS Traversal Starting from A\n\n")
        f.write(" -> ".join(traversal))

    print("\nResults saved to bfs_results.txt")


if __name__ == "__main__":
    main()
