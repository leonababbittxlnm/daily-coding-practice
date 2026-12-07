"""Day 7: 词频统计 (word frequency).

统计文本中每个单词出现的次数，并按次数降序、单词升序输出最常见的词。
"""

import re
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    """把 text 按非字母数字切分、统一小写，返回 {单词: 次数}。"""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return dict(Counter(words))


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """返回最常见的 n 个 (单词, 次数)，次数相同按单词升序保证结果稳定。"""
    counts = Counter(re.findall(r"[a-z0-9]+", text.lower()))
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


def main() -> None:
    text = "the quick brown fox jumps over the lazy dog the fox"
    print(word_frequency(text))
    print(most_common(text, 3))


if __name__ == "__main__":
    main()


# 自测
assert word_frequency("hello world hello") == {"hello": 2, "world": 1}
assert word_frequency("") == {}
assert word_frequency("Hello, HELLO! hello.") == {"hello": 3}
assert word_frequency("a b a c b a") == {"a": 3, "b": 2, "c": 1}
assert most_common("a b a c b a", 2) == [("a", 3), ("b", 2)]
assert most_common("x y z", 3) == [("x", 1), ("y", 1), ("z", 1)]
assert most_common("", 3) == []
