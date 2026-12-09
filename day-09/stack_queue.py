"""Day 9: 栈与队列 (stack and queue).

用 list 实现栈（后进先出），用 collections.deque 实现队列（先进先出），
并用栈做一个括号匹配检查。
"""

from collections import deque


class Stack:
    """后进先出（LIFO）栈。"""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


class Queue:
    """先进先出（FIFO）队列，基于 deque，popleft 为 O(1)。"""

    def __init__(self) -> None:
        self._items: deque = deque()

    def enqueue(self, item) -> None:
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def is_balanced(text: str) -> bool:
    """用栈检查 () [] {} 是否正确配对。"""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


def main() -> None:
    s = Stack()
    for x in [1, 2, 3]:
        s.push(x)
    print("stack pop order:", [s.pop(), s.pop(), s.pop()])

    q = Queue()
    for x in ["a", "b", "c"]:
        q.enqueue(x)
    print("queue out order:", [q.dequeue(), q.dequeue(), q.dequeue()])
    print("is_balanced '({[]})':", is_balanced("({[]})"))
    print("is_balanced '([)]':", is_balanced("([)]"))


if __name__ == "__main__":
    main()


# 自测
_s = Stack()
assert _s.is_empty() and len(_s) == 0
_s.push(1); _s.push(2); _s.push(3)
assert _s.peek() == 3 and len(_s) == 3
assert [_s.pop(), _s.pop(), _s.pop()] == [3, 2, 1]
assert _s.is_empty()

_q = Queue()
assert _q.is_empty()
_q.enqueue("a"); _q.enqueue("b"); _q.enqueue("c")
assert _q.peek() == "a" and len(_q) == 3
assert [_q.dequeue(), _q.dequeue(), _q.dequeue()] == ["a", "b", "c"]
assert _q.is_empty()

assert is_balanced("({[]})") is True
assert is_balanced("()[]{}") is True
assert is_balanced("([)]") is False
assert is_balanced("(((") is False
assert is_balanced("") is True
assert is_balanced("no brackets") is True
