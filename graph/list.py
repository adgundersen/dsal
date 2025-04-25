
def add_node(val, edges):
	pass


def pre_order_dfs(graph, target):
	pass


def bfs(graph, start, target):

	result = []

	seen = set()
	
	current_row = [start]

	while current_row:

		next_row = []

		while current_row:

			node = current_row.pop(0)

			if node in seen:

				continue

			result.append(node)

			seen.add(node)

			for neighbor in graph[node]:

				next_row.append(neighbor)

		current_row = next_row

		return result


def dijkstras(graph, start, end):

	pass


def get_permutations




def print_graph(graph):
	pass


nodes = [

	[1, 2, 3, 4],

	[2, 4],

	[1, 3, 4],

	[2, 4],

	[3]

]
