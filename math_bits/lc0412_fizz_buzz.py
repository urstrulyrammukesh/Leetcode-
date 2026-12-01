"""LeetCode 412. Fizz Buzz (Easy)
Approach: For each i, build the word from "Fizz" (divisible by 3) and "Buzz" (divisible by 5);
if it is empty, use the number.
Time O(n), space O(1) besides the output.
"""


class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        out = []
        for i in range(1, n + 1):
            word = ("Fizz" if i % 3 == 0 else "") + ("Buzz" if i % 5 == 0 else "")
            out.append(word or str(i))
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.fizzBuzz(3) == ["1", "2", "Fizz"]
    assert s.fizzBuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert s.fizzBuzz(15)[-1] == "FizzBuzz"
    print("lc412 ok")
