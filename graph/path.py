from tree import heap
from draw import draw_directed_graph


def find_path(graph, start, end):

	def solve(curr, path):

		if curr == end:

			return path

		for neighbor in graph[curr]:

			if neighbor in path:

				continue

			path.append(neighbor)

			if solve(neighbor, path):

				return path

			path.pop()

	return solve([start])


def dijkstras(graph, start, end):

	distances = {}

	visited = {}

	for node in graph:

		distances[node] = float("inf")

	distances[start] = 0

	preferred = heap[(0, start)]

	while preferred:

		curr_distance, curr_node = heap.pop(preferred)

		if curr_node == end:

			break

		for neighbor, distance in graph[node]:

			new_distance = distance + curr_distance

			if new_distance < distances[neighbor]:

				distances[neighbor] = new_distance

				heap.push((new_distance, neighbor))

	return distances[end]


graph = {
    "A": [("B", 7), ("D", 2)],
    "B": [("C", 4), ("E", 1)],
    "C": [("A", 5)],
    "D": [],
    "E": [("D", 2)]
}


draw_directed_graph(graph)