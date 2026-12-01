"""LeetCode 636. Exclusive Time of Functions (Medium)
Approach: Stack of running functions; on each log, credit the time since the previous log to the function on top
Time O(n), space O(n).
"""


class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        res, stack, prev = [0] * n, [], 0
        for log in logs:
            fid, kind, ts = log.split(":")
            fid, ts = int(fid), int(ts)
            if kind == "start":
                if stack:
                    res[stack[-1]] += ts - prev
                stack.append(fid)
                prev = ts
            else:
                res[stack.pop()] += ts - prev + 1
                prev = ts + 1
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.exclusiveTime(2, ["0:start:0", "1:start:2", "1:end:5", "0:end:6"]) == [3, 4]
    assert s.exclusiveTime(1, ["0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7"]) == [8]
    print("lc636 ok")
