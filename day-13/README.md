# Day 13: Anagram Check（字母异位词判断）

## 做法

- `is_anagram(a, b)`：把两个字符串统一小写、去掉空格等非字母数字字符，
  用 `collections.Counter` 统计每个字母的出现次数，计数器相等即为字母异位词。
- `group_anagrams(words)`：以排序后的字母计数为分组键，把单词列表按字母异位词分组。

## 运行方法

```bash
python3 day-13/anagram_check.py
```

输出 `All anagram checks passed!` 表示自测全部通过。
