def build_array_from_permutation(nums: list[int]) -> list[int]:
    """
    Builds a new array 'ans' such that ans[i] = nums[nums[i]].

    Args:
        nums: A zero-based permutation (list of integers).
              Example: [0, 2, 1, 5, 3, 4]

    Returns:
        A new array 'ans' built according to the rule.
              Example: [0, 1, 2, 4, 5, 3]
    """
    # 1. Initialize the answer array 'ans'.
    # It must have the same length as the input array 'nums'.
    n = len(nums)
    ans = [0] * n  # Pre-allocate the list with zeros

    # 2. Iterate through the indices of the array.
    for i in range(n):
        # 3. Apply the transformation rule: ans[i] = nums[nums[i]]
        # First, find the value at the current index: nums[i]
        inner_index = nums[i]

        # Second, use that value as the index for the next lookup: nums[inner_index]
        new_value = nums[inner_index]

        # Finally, assign the result to the answer array
        ans[i] = new_value

    return ans

# --- Example Usage ---

# Example 1:
nums1 = [0, 2, 1, 5, 3, 4]
ans1 = build_array_from_permutation(nums1)
print(f"Input: {nums1}")
print(f"Output: {ans1}")
# Expected Output Breakdown:
# i=0: ans[0] = nums[nums[0]] = nums[0] = 0
# i=1: ans[1] = nums[nums[1]] = nums[2] = 1
# i=2: ans[2] = nums[nums[2]] = nums[1] = 2
# i=3: ans[3] = nums[nums[3]] = nums[5] = 4
# i=4: ans[4] = nums[nums[4]] = nums[3] = 5
# i=5: ans[5] = nums[nums[5]] = nums[4] = 3

print("-" * 20)