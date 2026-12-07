# Day 7: 词频统计 (word frequency)

## 做法

- `word_frequency(text)`：用正则提取小写的字母数字单词，再用 `collections.Counter` 计数，返回普通 dict。
- `most_common(text, n)`：按次数降序、单词升序排序，取前 n 个，保证结果稳定。
- 时间复杂度 O(n)，空间复杂度 O(k)（k 为不同单词数）。

## 运行方法

```bash
python3 day-07/word_frequency.py
```

脚本内置 assert 自测，运行无报错即全部通过。
