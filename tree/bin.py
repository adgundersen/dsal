from search import Node


def invert(root):

	if not root:

		return

	invert(root.left)

	invert(root.right)

	root.left, root.right = root.right, root.left

	return root
