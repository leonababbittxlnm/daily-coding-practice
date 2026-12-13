"""Day 13: anagram check (字母异位词判断).

两个字符串是字母异位词，当且仅当它们由相同的字母组成，
只是排列顺序不同（忽略大小写和空格）。
"""

from collections import Counter


def _normalize(text: str) -> Counter:
    """去掉空格并统一小写，返回字母出现次数的计数器。"""
    return Counter(ch for ch in text.lower() if ch.isalnum())


def is_anagram(a: str, b: str) -> bool:
    """判断 a 和 b 是否互为字母异位词。"""
    return _normalize(a) == _normalize(b)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """把单词列表按字母异位词分组，组内保持原顺序。"""
    groups: dict[tuple, list[str]] = {}
    for word in words:
        key = tuple(sorted(_normalize(word).items()))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


if __name__ == "__main__":
    # is_anagram 自测
    assert is_anagram("listen", "silent") is True
    assert is_anagram("Triangle", "Integral") is True
    assert is_anagram("Dormitory", "dirty room") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("apple", "pale") is False
    assert is_anagram("", "") is True
    assert is_anagram("a", "A") is True

    # group_anagrams 自测
    groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(map(sorted, groups)) == [
        ["ate", "eat", "tea"],
        ["bat"],
        ["nat", "tan"],
    ]
    assert group_anagrams([]) == []
    assert group_anagrams(["solo"]) == [["solo"]]

    print("All anagram checks passed!")
