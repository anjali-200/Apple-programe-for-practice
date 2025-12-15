def build_array_from_permutation(nums: list[int]) -> list[int]:
    n = len(nums)
    ans = [0] * n  # Pre-allocate the list with zeros

    for i in range(n):
        inner_index = nums[i]

        new_value = nums[inner_index]

        ans[i] = new_value

    return ans

nums1 = [0, 2, 1, 5, 3, 4]
ans1 = build_array_from_permutation(nums1)
print(f"Input: {nums1}")
print(f"Output: {ans1}")

print("-" * 20)
