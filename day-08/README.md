# Day 8: 递归与斐波那契 (recursion / fibonacci)

## 做法

- `fib_recursive(n)`：朴素递归，按定义直接展开，重复计算多，时间复杂度约 O(2^n)，只适合小 n。
- `fib_memo(n)`：用 `functools.lru_cache` 做记忆化递归，时间复杂度 O(n)。
- `fib_iterative(n)`：迭代版，只保留前两个数，空间复杂度 O(1)。
- `factorial(n)`：递归阶乘，作为另一个基础递归例子。

## 运行方法

```bash
python3 day-08/fibonacci.py
```

脚本内置 assert 自测，运行无报错即全部通过。
