"""Day 3: 素数判断 (prime check).

判断一个整数是否为素数，并用埃拉托斯特尼筛法列出给定范围内的素数。
"""


def is_prime(n: int) -> bool:
    """n 为素数返回 True；n < 2 或有除 1 和自身外的因数返回 False。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """返回所有 <= limit 的素数（埃拉托斯特尼筛法）。"""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    return [i for i, flag in enumerate(sieve) if flag]


def main() -> None:
    for n in [2, 3, 17, 25, 97, 100]:
        print(f"{n}: {'prime' if is_prime(n) else 'not prime'}")
    print("primes up to 30:", primes_up_to(30))


if __name__ == "__main__":
    main()


# 自测
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(17) is True
assert is_prime(97) is True
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(-7) is False
assert is_prime(4) is False
assert is_prime(25) is False
assert is_prime(100) is False
assert primes_up_to(10) == [2, 3, 5, 7]
assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert primes_up_to(1) == []
