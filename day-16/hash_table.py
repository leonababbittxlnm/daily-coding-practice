"""Day 16: 哈希表 (hash table, separate chaining).

用拉链法实现一个小哈希表：键经 hash 取模落入桶中，
同一桶内的键值对以列表存放。支持 put / get / remove，
重复 put 覆盖旧值。
"""


_MISSING = object()


class HashTable:
    """容量固定的简单哈希表（不自动扩容，仅作练习）。"""

    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        return hash(key) % len(self._buckets)

    def put(self, key, value):
        """插入或更新键值对。"""
        bucket = self._buckets[self._index(key)]
        for i, (k, _v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key, default=None):
        """取键对应的值，不存在返回 default。"""
        for k, v in self._buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def remove(self, key):
        """删除键，存在返回 True，否则返回 False。"""
        bucket = self._buckets[self._index(key)]
        for i, (k, _v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key):
        return self.get(key, _MISSING) is not _MISSING

    def __len__(self):
        return self._size


def main():
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)  # 覆盖旧值
    print("apple:", table.get("apple"))
    print("banana:", table.get("banana"))
    print("orange:", table.get("orange", "not found"))
    print("size:", len(table))
    print("removed banana:", table.remove("banana"))
    print("size after remove:", len(table))


if __name__ == "__main__":
    main()


# 自测
_t = HashTable()
assert len(_t) == 0 and _t.get("x") is None and "x" not in _t
_t.put("a", 1)
_t.put("b", 2)
assert _t.get("a") == 1 and _t.get("b") == 2 and len(_t) == 2
assert "a" in _t and "z" not in _t
_t.put("a", 10)  # 覆盖，不增加长度
assert _t.get("a") == 10 and len(_t) == 2
# 整数键 1 与 9 在容量 8 的表里落入同一桶（1 % 8 == 9 % 8），验证冲突仍能区分
_t2 = HashTable(capacity=8)
_t2.put(1, "one")
_t2.put(9, "nine")
assert _t2.get(1) == "one" and _t2.get(9) == "nine" and len(_t2) == 2
_t2.put(17, "seventeen")
assert _t2.get(17) == "seventeen"
assert _t2.remove(9) is True and _t2.get(9) is None and len(_t2) == 2
assert _t2.remove(9) is False  # 已删除，再删返回 False
assert _t2.get(1) == "one"  # 删除同桶键不影响其他键
assert _t2.get("missing", "default") == "default"
