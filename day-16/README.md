# Day 16: 哈希表 (hash table)

## 做法

- `HashTable`：用拉链法实现，键经 `hash(key) % 容量` 落入桶中，同一桶内的键值对以列表存放。
- `put(key, value)`：键已存在则覆盖旧值，否则追加到桶尾；`get(key, default)`：找不到返回 `default`；`remove(key)`：删除成功返回 `True`，键不存在返回 `False`。
- `__contains__` / `__len__`：支持 `in` 判断和 `len()`。本实现容量固定（默认 8），不自动扩容，仅作练习。

## 运行方法

```bash
python3 day-16/hash_table.py
```

脚本内置 assert 自测，运行无报错即全部通过。
