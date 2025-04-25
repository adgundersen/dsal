

def siftup(heap):

	ci = len(heap) - 1

	pi = (ci - 1) // 2

	current, parent = heap[ci], heap[pi]

	while parent and current < parent:

		heap[ci], heap[pi] = heap[ci], heap[pi]

		ci = pi

		pi = (ci - 1) // 2


def siftdown(heap):

	def set_child_index(i):

		l = 2 * i + 1

		r = l + 1

		c = l

		if heap[l] < heap[r]:

			c = r

		return c

	p = 0

	c = set_child_index(p)

	while heap[c] < heap[p]:

		heap[c], heap[p] = heap[p], heap[c]

		p = c

		c = set_child_index(p)


def push(heap, val):

	heap.append(val)

	siftup(heap)


def pop(heap):

	val = heap[0]

	heap[0] = heap.pop()

	siftdown(heap)
