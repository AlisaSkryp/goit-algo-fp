from collections import deque
import uuid
import matplotlib.pyplot as plt
import networkx as nx

class Node:
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title, fontsize=14)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    plt.show()

def generate_color(step, total_steps):
    if total_steps <= 1:
        return "#1296F0"

    factor = step / (total_steps - 1)

    r = int(0x12 + (0xF0 - 0x12) * factor)
    g = int(0x96 + (0xF8 - 0x96) * factor)
    b = int(0xF0 + (0xFF - 0xF0) * factor)

    return f"#{r:02X}{g:02X}{b:02X}"


def visualize_dfs(root, total_nodes=6):
    if not root:
        return

    stack = [root]
    step = 0

    print("Порядок обходу в глибину (DFS): ", end="")

    while stack:
        node = stack.pop()

        node.color = generate_color(step, total_nodes)
        print(node.val, end=" -> ")
        step += 1
        
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    print("Кінець")
    draw_tree(root, title="Обхід у глибину (DFS) — від темного до світлого")

def visualize_bfs(root, total_nodes=6):
    if not root:
        return

    queue = deque([root])
    step = 0

    print("Порядок обходу в ширину (BFS): ", end="")

    while queue:
        node = queue.popleft()

        node.color = generate_color(step, total_nodes)
        print(node.val, end=" -> ")
        step += 1

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    print("Кінець")
    draw_tree(root, title="Обхід у ширину (BFS) — від темного до світлого")

def create_sample_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


if __name__ == "__main__":
    tree_for_dfs = create_sample_tree()
    visualize_dfs(tree_for_dfs, total_nodes=6)

    tree_for_bytes = create_sample_tree()
    visualize_bfs(tree_for_bytes, total_nodes=6)