"""
Лабораторная работа №1
Тема: Поиск кратчайших путей в графе алгоритмом Дейкстры

Автор: Бодров Владислав, МИИГАиК, 2026

Описание:
Программа реализует алгоритм Дейкстры для ориентированного
взвешенного графа с неотрицательными весами рёбер.

Особенности:
- Граф считывается из текстового файла;
- Используется представление графа через словарь смежности;
- Стартовая вершина вводится пользователем;
- Для каждой достижимой вершины выводится кратчайший маршрут;
- Алгоритм реализован без встроенных библиотечных функций.

Пример файла graph_data.txt:

A B 4
A C 1
C B 2
B D 5
C D 8
D E 3
E

Пример результата:

Введите стартовую вершину: A

Кратчайшие пути:
A -> ['A']
B -> ['A', 'C', 'B']
C -> ['A', 'C']
D -> ['A', 'C', 'B', 'D']
E -> ['A', 'C', 'B', 'D', 'E']
"""


def read_graph(file_name: str) -> dict:
    """
    Считывание графа из файла.

    Формат:
    A B 5  -> ребро A -> B весом 5
    F      -> вершина без исходящих рёбер
    """

    graph_data = {}

    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()

            # Вершина без рёбер
            if len(parts) == 1:
                vertex = parts[0]

                if vertex not in graph_data:
                    graph_data[vertex] = {}

            # Обычное ребро
            else:
                source, target, weight = parts[0], parts[1], int(parts[2])

                if source not in graph_data:
                    graph_data[source] = {}

                graph_data[source][target] = weight

                # Добавляем вершину-приёмник при отсутствии
                if target not in graph_data:
                    graph_data[target] = {}

    return graph_data


def find_min_vertex(distances: dict, visited: list):
    """
    Поиск необработанной вершины
    с минимальным текущим расстоянием.
    """

    min_distance = float("inf")
    min_vertex = None

    for vertex in distances:

        if vertex not in visited and distances[vertex] < min_distance:
            min_distance = distances[vertex]
            min_vertex = vertex

    return min_vertex


def restore_route(previous: dict, end_vertex: str) -> list:
    """
    Восстановление пути от стартовой вершины
    до указанной вершины.
    """

    route = []
    current = end_vertex

    while current is not None:
        route.insert(0, current)
        current = previous[current]

    return route


def dijkstra_algorithm(file_name: str):
    """
    Основная реализация алгоритма Дейкстры.
    """

    graph = read_graph(file_name)

    start_vertex = input("Введите стартовую вершину: ")

    visited = []

    distances = {
        start_vertex: 0
    }

    previous = {
        start_vertex: None
    }

    current_vertex = start_vertex

    while current_vertex is not None:

        current_distance = distances[current_vertex]

        neighbors = graph[current_vertex]

        for neighbor in neighbors:

            edge_weight = neighbors[neighbor]

            new_distance = current_distance + edge_weight

            if neighbor not in distances:
                distances[neighbor] = float("inf")
                previous[neighbor] = None

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex

        visited.append(current_vertex)

        current_vertex = find_min_vertex(distances, visited)

    return previous


if __name__ == "__main__":

    paths = dijkstra_algorithm("graph_data.txt")

    print("\nКратчайшие пути:")

    for vertex in paths:
        route = restore_route(paths, vertex)
        print(f"{vertex} -> {route}")