# Day 11: 两数之和 / 哈希表 (two sum)

## 做法

- `two_sum(values, target)`：一遍扫描，用 dict 记录已见值到下标的映射。
- 对当前值 `value`，先查 `target - value` 是否已在 dict 中，是则返回两个下标；否则把当前值存入 dict。
- 时间复杂度 O(n)，空间复杂度 O(n)，比双重循环的 O(n^2) 快。

## 运行方法

```bash
python3 day-11/two_sum.py
```

脚本内置 assert 自测，运行无报错即全部通过。
