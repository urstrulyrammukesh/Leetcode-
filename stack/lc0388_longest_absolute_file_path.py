"""LeetCode 388. Longest Absolute File Path (Medium)
Approach: Depth = number of tabs; keep the path length up to each depth and measure every file against it
Time O(n), space O(depth).
"""


class Solution:
    def lengthLongestPath(self, input: str) -> int:
        depth_len = {0: 0}
        best = 0
        for line in input.split("\n"):
            name = line.lstrip("\t")
            depth = len(line) - len(name)
            if "." in name:
                best = max(best, depth_len[depth] + len(name))
            else:
                depth_len[depth + 1] = depth_len[depth] + len(name) + 1
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.lengthLongestPath("dir\n\tsubdir1\n\tsubdir2\n\t\tfile.ext") == 20
    assert s.lengthLongestPath("dir\n\tsubdir1\n\t\tfile1.ext\n\t\tsubsubdir1\n\tsubdir2\n\t\tsubsubdir2\n\t\t\tfile2.ext") == 32
    assert s.lengthLongestPath("a") == 0
    print("lc388 ok")
