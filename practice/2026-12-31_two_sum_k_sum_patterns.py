from typing import List, Dict, Tuple

def two_sum(nums: List[int], target: int) -> Tuple[int, int]:
    """Return indices of the two numbers that add up to target."""
    seen: Dict[int, int] = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i
    raise ValueError("No two sum solution")

def k_sum(nums: List[int], target: int, k: int) -> List[List[int]]:
    """Find all unique k-tuples that sum to target using recursive hash/pointer reduction."""
    nums.sort()
    
    def helper(k_val: int, start: int, target_val: int) -> List[List[int]]:
        res = []
        if k_val < 2 or start >= len(nums):
            return res
            
        if k_val == 2:
            left, right = start, len(nums) - 1
            while left < right:
                s = nums[left] + nums[right]
                if s == target_val:
                    res.append([nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif s < target_val:
                    left += 1
                else:
                    right -= 1
        else:
            i = start
            while i < len(nums) - k_val + 1:
                if i == start or nums[i] != nums[i - 1]:
                    sub_res = helper(k_val - 1, i + 1, target_val - nums[i])
                    for subset in sub_res:
                        res.append([nums[i]] + subset)
                i += 1
        return res

    return helper(k, 0, target)

if __name__ == '__main__':
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    
    k_res = k_sum([1, 0, -1, 0, -2, 2], 0, 4)
    assert len(k_res) == 3
    
    print("Two-Sum & K-Sum Hash Index Patterns assertions passed successfully.")
