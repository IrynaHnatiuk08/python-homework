from collections import deque


def bfs(graph, start):

    visited = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        print(f"BFS відвідано: {node}")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


def dfs(graph, node, visited=None):

    if visited is None:
        visited = set()

    visited.add(node)
    print(f"DFS відвідано: {node}")
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def dijkstra(graph, start, target):

    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    visited = set()

    while len(visited) < len(graph):
        current = None
        min_distance = float('inf')
        for node in graph:
            if node not in visited and distances[node] < min_distance:
                min_distance = distances[node]
                current = node

        if current is None or current == target:
            break

        visited.add(current)
        for neighbor, weight in graph[current].items():
            new_distance = distances[current] + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

    if distances[target] == float('inf'):
        return float('inf'), []

    path = []
    node = target
    while node is not None:
        path.append(node)
        node = previous[node]
    return distances[target], path[::-1]


if __name__ == "__main__":

    graph = [
        [1, 2],
        [3, 4],
        [5],
        [],
        [5],
        []
    ]
    start = 0

    print("Для обходу графу ушир:")
    bfs(graph, start)

    print("\nДля пошуку углиб:")
    dfs(graph, start)


    graph_weighted = {
        'A': {'B': 3, 'C': 6, 'D': 1},
        'B': {'A': 3, 'E': 8},
        'C': {'A': 6, 'D': 4, 'E': 4},
        'D': {'A': 1, 'C': 4, 'E': 12},
        'E': {'B': 8, 'C': 4, 'D': 12}
    }

    distance, path = dijkstra(graph_weighted, 'A', 'E')
    print("\nАлгоритм Дейкстри:")
    print(f"Найкоротша відстань з A до E: {distance}")
    print(f"Маршрут: {' -> '.join(path)}")