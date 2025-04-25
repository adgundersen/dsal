


def get_permutations(nums):

	result = []

	for i in range(len(nums)):

		choice = nums.pop(i)

		for perm in get_permutations(nums):

			result.append([choice] + perm)

		nums.insert(i, choice)

	return result
