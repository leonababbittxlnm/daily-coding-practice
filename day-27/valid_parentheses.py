"""Day 27: valid parentheses (stack).

Given a string of brackets `()`, `[]` and `{}`, decide whether every
bracket is closed by the right kind of bracket, in the right order.
The classic tool is a stack:

- push every opening bracket onto the stack;
- on a closing bracket, the top of the stack must be the matching
  opener — pop it. If the stack is empty or the top does not match,
  the string is invalid;
- at the end the stack must be empty, otherwise some opener was
  never closed.

Characters that are not brackets are ignored, so the functions also
work on expressions like `a * (b + c)`.

`is_valid` answers the yes/no question. `first_mismatch` points at
the problem: it returns the index of the first character that breaks
the balance, or the index of the earliest opener left unclosed, or -1
when the string is valid.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = set(PAIRS.values())
CLOSERS = set(PAIRS)


def is_valid(s):
    """Return True if every bracket in `s` is properly matched."""
    return first_mismatch(s) == -1


def first_mismatch(s):
    """Return the index of the first bracket that breaks the balance.

    Returns -1 when `s` is valid. A closing bracket with no matching
    opener (or the wrong opener on top) is reported at its own index;
    leftover openers are reported at the earliest unmatched one.
    """
    stack = []  # each entry is (opener, index)
    for i, ch in enumerate(s):
        if ch in OPENERS:
            stack.append((ch, i))
        elif ch in CLOSERS:
            if not stack or stack[-1][0] != PAIRS[ch]:
                return i
            stack.pop()
    if stack:
        return stack[0][1]
    return -1


def _test_is_valid():
    assert is_valid("")
    assert is_valid("()")
    assert is_valid("()[]{}")
    assert is_valid("{[]}")
    assert is_valid("([{}])")
    assert is_valid("a * (b + [c - {d}])")  # non-brackets ignored
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("(((")
    assert not is_valid(")))")
    assert not is_valid("(()")
    assert not is_valid("())")
    assert not is_valid("([)]")


def _test_first_mismatch():
    assert first_mismatch("") == -1
    assert first_mismatch("()[]{}") == -1
    assert first_mismatch("([{}])") == -1
    # Wrong kind of closer, at its own index.
    assert first_mismatch("(]") == 1
    assert first_mismatch("([)]") == 2
    assert first_mismatch("{[}]") == 2
    # Closer with nothing to close.
    assert first_mismatch("())") == 2
    assert first_mismatch(")") == 0
    # Leftover opener: earliest unmatched one.
    assert first_mismatch("(((") == 0
    assert first_mismatch("(()") == 0
    assert first_mismatch("()(") == 2
    # The mismatch is found before a later leftover matters.
    assert first_mismatch("([)](") == 2


def _test_consistency():
    samples = [
        "", "()", "[]", "{}", "()[]{}", "{[]}", "([{}])",
        "(]", "([)]", "(((", ")))", "(()", "())", "([)](",
        "a(b)c", "x{y[z]w}v", "no brackets at all",
    ]
    for s in samples:
        assert is_valid(s) == (first_mismatch(s) == -1)


if __name__ == "__main__":
    _test_is_valid()
    _test_first_mismatch()
    _test_consistency()
    print("All valid-parentheses self-tests passed.")
