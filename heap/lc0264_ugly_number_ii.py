"""LeetCode 264. Ugly Number II (Medium)
Approach: Three pointers into the list of ugly numbers found so far; the next one is the smallest
of ugly[i2] * 2, ugly[i3] * 3 and ugly[i5] * 5. Move every pointer that produced it (this also
skips duplicates like 6 = 2 * 3 = 3 * 2).
Time O(n), space O(n).
"""


class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1]
        i2 = i3 = i5 = 0
        while len(ugly) < n:
            a, b, c = ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5
            nxt = min(a, b, c)
            ugly.append(nxt)
            if nxt == a:
                i2 += 1
            if nxt == b:
                i3 += 1
            if nxt == c:
                i5 += 1
        return ugly[-1]


if __name__ == "__main__":
    s = Solution()
    assert s.nthUglyNumber(10) == 12
    assert s.nthUglyNumber(1) == 1
    assert [s.nthUglyNumber(i) for i in range(1, 16)] == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24]
    assert s.nthUglyNumber(1690) == 2123366400
    print("lc264 ok")
