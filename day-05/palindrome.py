"""Day 5: 回文判断 (palindrome check).

判断一个字符串在忽略大小写和非字母数字字符后是否为回文。
"""

import re


def is_palindrome(text: str) -> bool:
    """忽略大小写与非字母数字字符后，判断 text 是否为回文。"""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "Racecar",
        "A man, a plan, a canal: Panama",
        "hello",
        "12321",
        "",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    main()


# 自测
assert is_palindrome("Racecar") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("No 'x' in Nixon") is True
assert is_palindrome("Madam, I'm Adam") is True
assert is_palindrome("Was it a car or a cat I saw?") is True
assert is_palindrome("hello") is False
assert is_palindrome("12345") is False
assert is_palindrome("12321") is True
assert is_palindrome("") is True
assert is_palindrome("a") is True
