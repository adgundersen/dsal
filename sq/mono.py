


def nextGreater(nums):

	ln = len(nums)

	res = [-1] * ln

	stack = []

	for i in range(ln):

		curr = nums[i]

		while stack and curr > stack[-1][0]:

			write = stack.pop()

			res[write[1]] = nums[i]

		stack.append((nums[i], i))

	return res



def nextGreaterV2(nums):

	ln = len(nums)

	res = [-1] * ln

	stack = []

	for i in reversed(range(ln)):

		curr = nums[i]

		while stack and curr > stack[-1]:

			stack.pop()

		if stack:

			res[i] = stack[-1]

		stack.append(curr)

	return res
