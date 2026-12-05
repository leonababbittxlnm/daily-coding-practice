# Day 5: 回文判断 (Palindrome Check)

## 做法

- 用正则去掉所有非字母数字字符，并统一转小写；
- 将处理后的字符串与它的反转比较，相等即为回文。
- 时间复杂度 O(n)，空间复杂度 O(n)。

## 运行方法

```bash
python3 day-05/palindrome.py
```

脚本内置 assert 自测，运行无报错即全部通过。
