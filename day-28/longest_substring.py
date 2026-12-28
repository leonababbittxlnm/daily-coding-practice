"""Day 28: 最长无重复子串 (longest substring without repeating characters).

滑动窗口 + 哈希表：右端不断往前扩，左端只在遇到重复字符时才往前跳，
窗口里永远是没有重复字符的一段，窗口的最大长度就是答案。
"""


def longest_substring(s: str) -> int:
    """返回 s 中最长无重复字符子串的长度。"""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


def longest_substring_text(s: str) -> str:
    """返回 s 中的一个最长无重复字符子串（有多个时返回最先出现的）。"""
    last_seen: dict[str, int] = {}
    left = 0
    best_left = 0
    best_len = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        if right - left + 1 > best_len:
            best_len = right - left + 1
            best_left = left
    return s[best_left:best_left + best_len]


if __name__ == "__main__":
    # --- 长度 ---
    assert longest_substring("") == 0
    assert longest_substring("a") == 1
    assert longest_substring(" ") == 1
    assert longest_substring("abcabcbb") == 3
    assert longest_substring("bbbbb") == 1
    assert longest_substring("pwwkew") == 3
    assert longest_substring("abcdef") == 6
    assert longest_substring("abba") == 2
    assert longest_substring("dvdf") == 3
    assert longest_substring("aab") == 2
    assert longest_substring("au") == 2
    assert longest_substring("tmmzuxt") == 5
    assert longest_substring("abcdeafgh") == 8
    # --- 子串本身 ---
    assert longest_substring_text("") == ""
    assert longest_substring_text("abcabcbb") == "abc"
    assert longest_substring_text("pwwkew") == "wke"
    assert longest_substring_text("bbbbb") == "b"
    assert longest_substring_text("abba") == "ab"
    assert longest_substring_text("dvdf") == "vdf"
    assert longest_substring_text("tmmzuxt") == "mzuxt"
    assert len(longest_substring_text("abcdeafgh")) == 8
    print("all self-tests passed")
