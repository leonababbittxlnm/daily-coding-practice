# Day 25: LRU Cache（最近最少使用缓存）

LRU 缓存最多存 `capacity` 项，满了就淘汰最久没用过的那一项；
`get` 和 `put` 都是 O(1)。做法是把本仓库已有的两样东西拼起来：
哈希表（Day 16）把 key 映射到节点，双向链表（Day 10）按使用先后
排节点——最近用过的在头，最久没用过的在尾。用头尾两个哨兵节点，
插入和删除就不用再为链表两端写特殊情况。

`get(key)` 返回值并把节点移到链表头，key 不存在返回 -1；
`put(key, value)` 已有 key 就原地更新并移到头，新 key 插到头，
超容量时淘汰尾部节点。容量为 0 时什么都存不住。

## Run

```bash
python3 day-25/lru_cache.py
```

## Self-test

脚本内置少量 `assert` 自测：教科书式的容量 2 操作序列、更新已有
key 不触发淘汰、访问会刷新使用顺序、容量 1 与容量 0 的边界、查不
存在的 key 与负容量报错。运行通过会打印
`All LRU cache self-tests passed.`。
