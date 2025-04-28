import networkx as nx
import matplotlib.pyplot as plt
import networkx.drawing.nx_pydot as pydot

from .load import load_yaml


def draw_directed_graph(graph):

    G = nx.Graph()

    for node, edges in graph.items():

        for neighbor, weight in edges:

            print(node, neighbor)

            G.add_edge(node, neighbor, weight=weight)

    options = load_yaml("./draw/options.yml")

    nx.draw_networkx(G, **options)

    __plot(G)


# def draw_binary_tree(node):

#     G = nx.Graph()

#     edges = get_edges(node)

#     G.add_edges_from(edges)

#     pos = pydot.graphviz_layout(G, prog="dot")

#     plot(G, pos)


def __plot(G):

    ax = plt.gca()

    ax.margins(0.20)

    plt.axis("off")

    plt.show()
