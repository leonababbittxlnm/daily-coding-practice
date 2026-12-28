# Day 28: 最长无重复子串（longest substring without repeating characters，滑动窗口）

找一个字符串里最长的一段，要求里面没有重复字符，比如
`"abcabcbb"` 的答案是 3（`"abc"`），`"pwwkew"` 的答案是 3（`"wke"`）。
做法是滑动窗口加哈希表：

- 右端 `right` 从左往右扫，每个字符记下它上一次出现的位置；
- 如果当前字符在窗口里出现过，左端 `left` 就直接跳到上一次出现位置的后一位；
- 窗口 `[left, right]` 里永远没有重复字符，它的宽度就是以 `right` 结尾的最长无重复子串；
- 全程记下最大的窗口宽度，就是答案。

关键点：左端只往前跳，从不后退，所以整个字符串只扫一遍，时间 O(n)；
`last_seen` 字典存每个字符最近出现的位置，空间 O( min(n, 字符集大小) )。
左端跳过重复字符时，窗口里被跳过的字符不用逐个删除——`last_seen[ch] >= left`
这个判断就自动把它们排除在窗口之外了。

`longest_substring` 只返回最长长度；`longest_substring_text` 还返回一个
最长的子串本身（有多个时返回最先出现的那个）。

新主题：之前有双指针思想的练习（Day 6 二分查找、Day 11 两数之和），但滑动窗口
是第一次出现；窗口左右端配合哈希表去重的写法也是新的，不重复。

## Run

```bash
python3 day-28/longest_substring.py
```

## Self-test

脚本内置少量 `assert` 自测：空串、单字符、空格、全相同字符、全不相同、
经典用例 `abcabcbb` / `pwwkew` / `dvdf` / `tmmzuxt`、窗口收缩后又扩大的
`abba`、以及 `longest_substring_text` 逐项核对返回的子串。
