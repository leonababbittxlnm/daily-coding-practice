"""Day 10: 单链表 (singly linked list).

实现单链表的尾插、遍历、查找、删除和原地反转。
"""

from __future__ import annotations


class Node:
    def __init__(self, value, nxt: "Node | None" = None) -> None:
        self.value = value
        self.next = nxt


class LinkedList:
    def __init__(self, values=None) -> None:
        self.head: Node | None = None
        self._size = 0
        for v in values or []:
            self.append(v)

    def append(self, value) -> None:
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next is not None:
                cur = cur.next
            cur.next = node
        self._size += 1

    def to_list(self) -> list:
        out = []
        cur = self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out

    def find(self, value) -> bool:
        cur = self.head
        while cur is not None:
            if cur.value == value:
                return True
            cur = cur.next
        return False

    def delete(self, value) -> bool:
        """删除第一个等于 value 的节点，成功返回 True。"""
        prev, cur = None, self.head
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def reverse(self) -> None:
        """原地反转链表，只改指针，空间复杂度 O(1)。"""
        prev, cur = None, self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        self.head = prev

    def __len__(self) -> int:
        return self._size


def main() -> None:
    ll = LinkedList([1, 2, 3, 4])
    print(ll.to_list())
    ll.delete(2)
    print("after delete 2:", ll.to_list())
    ll.reverse()
    print("reversed:", ll.to_list())


if __name__ == "__main__":
    main()


# 自测
_ll = LinkedList()
assert len(_ll) == 0 and _ll.to_list() == []
_ll.append(1); _ll.append(2); _ll.append(3)
assert _ll.to_list() == [1, 2, 3] and len(_ll) == 3
assert _ll.find(2) is True and _ll.find(9) is False
assert _ll.delete(1) is True and _ll.to_list() == [2, 3]
assert _ll.delete(9) is False and len(_ll) == 2
_ll.reverse()
assert _ll.to_list() == [3, 2]
assert LinkedList([1, 2, 3, 4]).to_list() == [1, 2, 3, 4]
_one = LinkedList([42]); _one.reverse()
assert _one.to_list() == [42]
