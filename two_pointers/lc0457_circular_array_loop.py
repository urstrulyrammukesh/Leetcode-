"""LeetCode 457. Circular Array Loop (Medium)
Approach: Floyd slow/fast pointers from each start, moving only while the direction stays the same; reject 1-length loops; zero out explored paths
Time O(n), space O(1).
"""


class Solution:
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)

        def nxt(i):
            return (i + nums[i]) % n

        for i in range(n):
            sign = nums[i]
            if sign == 0:
                continue
            slow, fast = i, nxt(i)
            while nums[fast] * sign > 0 and nums[nxt(fast)] * sign > 0:
                if slow == fast:
                    if slow == nxt(slow):
                        break
                    return True
                slow, fast = nxt(slow), nxt(nxt(fast))
            j = i
            while nums[j] * sign > 0:
                k = nxt(j)
                nums[j] = 0
                j = k
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.circularArrayLoop([2, -1, 1, 2, 2]) is True
    assert s.circularArrayLoop([-1, -2, -3, -4, -5, 6]) is False
    assert s.circularArrayLoop([1, -1, 5, 1, 4]) is True
    assert s.circularArrayLoop([-1, 2]) is False
    print("lc457 ok")
