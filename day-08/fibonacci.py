"""Day 8: 递归与斐波那契 (recursion / fibonacci).

用递归、记忆化递归和迭代三种方式计算斐波那契数，并用递归算阶乘做对照。
"""

from functools import lru_cache


def fib_recursive(n: int) -> int:
    """朴素递归：fib(0)=0, fib(1)=1；n 较大时重复计算很多，只适合小 n。"""
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


@lru_cache(maxsize=None)
def fib_memo(n: int) -> int:
    """记忆化递归：缓存已算结果，时间复杂度降到 O(n)。"""
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


def fib_iterative(n: int) -> int:
    """迭代版：只保留前两个数，空间复杂度 O(1)。"""
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def factorial(n: int) -> int:
    """递归阶乘：factorial(0)=1, factorial(n)=n*factorial(n-1)。"""
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def main() -> None:
    print([fib_iterative(i) for i in range(11)])
    print("fib_memo(30):", fib_memo(30))
    print("factorial(5):", factorial(5))


if __name__ == "__main__":
    main()


# 自测
assert [fib_recursive(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
assert [fib_memo(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
assert [fib_iterative(i) for i in range(11)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
assert fib_memo(30) == fib_iterative(30) == 832040
assert factorial(0) == 1
assert factorial(5) == 120
