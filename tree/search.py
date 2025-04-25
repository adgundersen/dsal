from sort import merge_sort


class Node:

	def __init__(self, val, left, right):
		self.val = val
		self.left = left
		self.right = right


def treeify(nums, l, r):

	if l <= r

		m = (l + r) // 2

		root = Node(nums[m])

		root.left = treeify(l, m - 1)

		root.right = treeify(m + 1, r)

		return root


def add_node(root, node):

	if node.val < root.val:

		if not root.left:

			root.left = node

			return

		add_node(root.left, node)

	elif node.val > root.val:

		if not root.right:

			root.left = node

			return

		add_node(root.right, node)


def inorder_dfs(root):

	vals = []

	if root:

		vals.extend(inorder_dfs(root.left))

		vals.append(root.val)

		vals.extend(inorder_dfs(root.right))

	return vals


def balance(root):

	vals = inorder_dfs(root)

	treeify(vals)


def bfs(root):

	result = []

	current_row = [root]

	while current_row:

		next_row = []

		while current_row:

			node = q.pop(0)

			if node:

				result.append(node.val)

				next_row.append(node.left)

				next_row.append(node.right)

		current_row = next_row

def invert(root):
	


treeify([1, 2, 3, 4, 5, 6, 7, 8, 9])