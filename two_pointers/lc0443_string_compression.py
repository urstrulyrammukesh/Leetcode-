"""LeetCode 443. String Compression (Medium)
Approach: A read pointer walks over runs of the same character; a write pointer writes the
character and, for runs longer than 1, the digits of the run length, in place.
Time O(n), space O(1).
"""


class Solution:
    def compress(self, chars: list[str]) -> int:
        write = read = 0
        while read < len(chars):
            ch, start = chars[read], read
            while read < len(chars) and chars[read] == ch:
                read += 1
            chars[write] = ch
            write += 1
            if read - start > 1:
                for d in str(read - start):
                    chars[write] = d
                    write += 1
        return write


if __name__ == "__main__":
    s = Solution()
    chars = ["a", "a", "b", "b", "c", "c", "c"]
    n = s.compress(chars)
    assert chars[:n] == ["a", "2", "b", "2", "c", "3"]
    chars = ["a"]
    assert s.compress(chars) == 1 and chars == ["a"]
    chars = ["a"] + ["b"] * 12
    n = s.compress(chars)
    assert chars[:n] == ["a", "b", "1", "2"]
    print("lc443 ok")
