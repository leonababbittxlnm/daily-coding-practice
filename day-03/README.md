# Day 3: 素数判断 (prime check)

## 做法

- `is_prime(n)`：试除法。小于 2 的不是素数；2 是素数；偶数直接排除；之后只试奇数因子到 `sqrt(n)`。
- `primes_up_to(limit)`：埃拉托斯特尼筛法，返回所有 `<= limit` 的素数。

## 运行

```bash
python3 day-03/prime.py
```

脚本末尾附带 `assert` 自测，运行通过即表示自测全部通过。
