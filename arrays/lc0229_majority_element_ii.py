"""LeetCode 229. Majority Element II (Medium)
Approach: Boyer-Moore voting with two candidates (at most two values can appear more than n/3
times), then a second pass to check that each candidate really does.
Time O(n), space O(1).
"""


class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        a, b, count_a, count_b = None, None, 0, 0
        for x in nums:
            if x == a:
                count_a += 1
            elif x == b:
                count_b += 1
            elif count_a == 0:
                a, count_a = x, 1
            elif count_b == 0:
                b, count_b = x, 1
            else:
                count_a -= 1
                count_b -= 1
        return [c for c in (a, b) if c is not None and nums.count(c) > len(nums) // 3]


if __name__ == "__main__":
    s = Solution()
    assert s.majorityElement([3, 2, 3]) == [3]
    assert s.majorityElement([1]) == [1]
    assert sorted(s.majorityElement([1, 2])) == [1, 2]
    assert s.majorityElement([1, 2, 3]) == []
    assert sorted(s.majorityElement([2, 2, 1, 1, 1, 2, 2])) == [1, 2]  # 1 appears 3 > 7/3 times too
    assert s.majorityElement([2, 2, 1, 3, 2, 2]) == [2]
    print("lc229 ok")
