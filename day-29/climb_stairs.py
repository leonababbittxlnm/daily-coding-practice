"""Day 29: 爬楼梯 (climbing stairs, 动态规划).

楼梯一共 n 阶, 一次可以走 1 阶或 2 阶, 问有多少种不同的走法.

递推关系: 到达第 n 阶的最后一步, 要么从 n-1 走 1 阶上来,
要么从 n-2 走 2 阶上来, 所以

    f(n) = f(n-1) + f(n-2),  f(0) = 1, f(1) = 1

也就是斐波那契数列. 但这里的重点不是数列本身, 而是这个
"最后一步只有两种来源" 的递推思路: 很多计数类动态规划
都是这样从终点往回想出来的.

`climb_stairs` 用 O(1) 空间的迭代写这个递推;
`climb_stairs_memo` 用带记忆的递归写同一条递推, 两者互相印证;
`climb_stairs_k` 把步长推广到任意集合, 比如一次能走 1/2/3 阶.
"""


def climb_stairs(n: int) -> int:
    """一次走 1 或 2 阶, 爬 n 阶楼梯的走法数 (迭代, O(n) 时间, O(1) 空间)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    # a = f(i-2), b = f(i-1); 从 i = 2 开始往上推.
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def climb_stairs_memo(n: int, _memo: dict | None = None) -> int:
    """同一条递推的带记忆递归写法, 与 climb_stairs 互相印证."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if _memo is None:
        _memo = {0: 1, 1: 1}
    if n not in _memo:
        _memo[n] = climb_stairs_memo(n - 1, _memo) + climb_stairs_memo(n - 2, _memo)
    return _memo[n]


def climb_stairs_k(n: int, steps=(1, 2, 3)) -> int:
    """一次能走 steps 里的任意步长, 爬 n 阶的走法数.

    递推: f(n) = sum(f(n - s) for s in steps if s <= n),
    f(0) = 1 (空走法算一种, 是递推的起点).
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if not steps:
        raise ValueError("steps must not be empty")
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        dp[i] = sum(dp[i - s] for s in steps if s <= i)
    return dp[n]


def _brute_force(n: int, steps=(1, 2)) -> int:
    """暴力枚举所有走法 (只用来交叉验证小 n)."""
    if n == 0:
        return 1
    return sum(_brute_force(n - s, steps) for s in steps if s <= n)


if __name__ == "__main__":
    # 已知值: f(0..10) = 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
    known = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    for n, want in enumerate(known):
        assert climb_stairs(n) == want, (n, climb_stairs(n), want)
        assert climb_stairs_memo(n) == want, (n, climb_stairs_memo(n), want)

    # 迭代与递归互相印证到 n = 50.
    for n in range(51):
        assert climb_stairs(n) == climb_stairs_memo(n), n

    # 推广版退化到 (1, 2) 时与原版一致.
    for n in range(31):
        assert climb_stairs_k(n, (1, 2)) == climb_stairs(n), n

    # 推广版与暴力枚举交叉验证 (小 n).
    for n in range(13):
        assert climb_stairs_k(n, (1, 2)) == _brute_force(n, (1, 2)), n
        assert climb_stairs_k(n, (1, 2, 3)) == _brute_force(n, (1, 2, 3)), n

    # 推广版已知值: 步长 1/2/3 时 f(0..6) = 1, 1, 2, 4, 7, 13, 24
    assert [climb_stairs_k(n, (1, 2, 3)) for n in range(7)] == [1, 1, 2, 4, 7, 13, 24]

    # 非法输入.
    for bad in (-1, -5):
        try:
            climb_stairs(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"climb_stairs({bad}) should raise ValueError")
        try:
            climb_stairs_k(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"climb_stairs_k({bad}) should raise ValueError")
    try:
        climb_stairs_k(5, ())
    except ValueError:
        pass
    else:
        raise AssertionError("empty steps should raise ValueError")

    print("All climb-stairs self-tests passed.")
