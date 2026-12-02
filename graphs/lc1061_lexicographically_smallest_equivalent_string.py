"""LeetCode 1061. Lexicographically Smallest Equivalent String (Medium)
Approach: Union-find over the 26 letters, always keeping the smaller letter as the
root, so find(c) is the smallest letter equivalent to c. Map each letter of baseStr.
Time O((n + m) * a(26)), space O(1).
"""


class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        parent = list(range(26))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in zip(s1, s2):
            ra, rb = find(ord(a) - 97), find(ord(b) - 97)
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)

        return "".join(chr(find(ord(c) - 97) + 97) for c in baseStr)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestEquivalentString("parker", "morris", "parser") == "makkek"
    assert sol.smallestEquivalentString("hello", "world", "hold") == "hdld"
    assert sol.smallestEquivalentString("leetcode", "programs", "sourcecode") == "aauaaaaada"
    print("lc1061 ok")
