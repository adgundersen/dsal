
class Node:

	def __init__(self, val, nxt):
		self.val = val
		self.nxt = nxt



def reverse(head):

	prev = None

	while head:

		nxt = head.nxt

		head.nxt = prev

		prev = head

		curr = nxt

	return prev


def find(head, val):

	while head:

		if head.val == val:

			return head

		head = head.nxt

	return False


def remove(head, val):

	dummy = Node()

	dummy.nxt = head

	prev = dummy

	while head != head.val:

		prev = head

		head = head.nxt

	prev.nxt = head.nxt

	return dummy.nxt