"""LeetCode 393. UTF-8 Validation (Medium)
Approach: Read the lead byte's high bits to know how many 10xxxxxx continuation bytes must follow
Time O(n), space O(1).
"""


class Solution:
    def validUtf8(self, data: list[int]) -> bool:
        need = 0
        for byte in data:
            if need:
                if byte >> 6 != 0b10:
                    return False
                need -= 1
            elif byte >> 7 == 0:
                continue
            elif byte >> 5 == 0b110:
                need = 1
            elif byte >> 4 == 0b1110:
                need = 2
            elif byte >> 3 == 0b11110:
                need = 3
            else:
                return False
        return need == 0


if __name__ == "__main__":
    s = Solution()
    assert s.validUtf8([197, 130, 1])
    assert not s.validUtf8([235, 140, 4])
    assert not s.validUtf8([145])
    print("lc393 ok")
