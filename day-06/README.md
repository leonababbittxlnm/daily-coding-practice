# Day 6: 二分查找 (binary search)

## 做法

- `binary_search(values, target)`：在有序列表上维护 `[lo, hi]` 区间，每次取中点比较，区间减半；找到返回下标，不存在返回 `-1`。
- `lower_bound(values, target)`：bisect 风格，返回第一个 `>= target` 的位置。
- 时间复杂度 O(log n)，空间复杂度 O(1)。前提是列表已排序。

## 运行方法

```bash
python3 day-06/binary_search.py
```

脚本内置 assert 自测，运行无报错即全部通过。
