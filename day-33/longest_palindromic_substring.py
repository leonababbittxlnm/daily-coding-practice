"""Day 33: 最长回文子串 (longest palindromic substring, 中心扩展法).

给定一个字符串, 找出其中最长的回文子串, 返回这个子串.

做法: 每个回文串都有一个中心. 对字符串的每个位置, 分别以它
为中心 (奇数长度) 和以它与下一个字符之间为中心 (偶数长度),
向两边同时扩展, 直到两边字符不同为止, 记下能扩展到的最长
回文串; 所有中心里最长的那个就是答案.

这个思路的关键是回文串由中心唯一确定: 任何一个回文串, 它的
中心必然是某个位置或某两个相邻字符之间, 所以枚举全部 2n-1
个中心并各自扩展到最远, 就一定能找到全局最长. 扩展时一旦两
边字符不同就停, 不需要回头.

`longest_palindrome` 不修改输入, 返回最长回文子串. 有多个
同样最长的回文串时返回最先出现的那个.
"""

import random


def longest_palindrome(s: str) -> str:
    """返回最长回文子串 (O(n^2) 时间, O(1) 额外空间)."""
    if not s:
        return ""
    start = 0
    max_len = 1
    for center in range(len(s)):
        # 奇数长度: 中心是 s[center] 自己
        left = right = center
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > max_len:
                start = left
                max_len = right - left + 1
            left -= 1
            right += 1
        # 偶数长度: 中心在 s[center] 与 s[center + 1] 之间
        left, right = center, center + 1
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > max_len:
                start = left
                max_len = right - left + 1
            left -= 1
            right += 1
    return s[start:start + max_len]


def _brute_force(s: str) -> str:
    """暴力对照: 枚举所有子串, 取最长的回文串 (同样最长时取最先出现)."""
    best = ""
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j + 1]
            if sub == sub[::-1] and len(sub) > len(best):
                best = sub
    return best


def _self_tests() -> None:
    assert longest_palindrome("babad") in ("bab", "aba")  # 经典例子, 两个答案都对
    assert longest_palindrome("cbbd") == "bb"  # 经典例子, 偶数长度
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("ac") in ("a", "c")  # 长度 1, 取最先出现
    assert longest_palindrome("aaaa") == "aaaa"  # 全相同
    assert longest_palindrome("abcde") == "a"  # 没有长度大于 1 的回文串
    assert longest_palindrome("racecar") == "racecar"  # 整个串就是回文
    assert longest_palindrome("abacdfgdcaba") == "aba"  # 两端各有一个, 取最先出现
    assert longest_palindrome("") == ""
    assert longest_palindrome("aaabaaaa") == "aaabaaa"

    random.seed(33)
    alphabet = "aabbc"
    for _ in range(200):
        n = random.randint(0, 12)
        s = "".join(random.choice(alphabet) for _ in range(n))
        got = longest_palindrome(s)
        want = _brute_force(s)
        assert got == want, (s, got, want)
        assert got == got[::-1]  # 返回的一定是回文串
    print("All self-tests passed (200 random strings cross-checked).")


if __name__ == "__main__":
    _self_tests()
    print(longest_palindrome("babad"))
    print(longest_palindrome("cbbd"))
