"""Day 25: LRU cache.

An LRU (least recently used) cache keeps at most `capacity` items and
evicts the item that has not been used for the longest whenever it is
full. Both `get` and `put` run in O(1) time.

The trick is combining two structures this repo already covered:
a hash table (Day 16) maps each key to its node in O(1), and a doubly
linked list (Day 10) keeps the nodes ordered by recency — most recently
used at the head, least recently used at the tail. Dummy head/tail
sentinel nodes mean insertion and removal never need special cases
for the ends of the list.

`get(key)` returns the value and moves the node to the head; a missing
key returns -1 and changes nothing. `put(key, value)` updates an
existing key in place (and moves it to the head) or inserts a new node
at the head, evicting the tail node when the cache is over capacity.
A capacity of 0 holds nothing: every `put` is immediately evicted.
"""


class _Node:
    """One cache entry: a key/value pair plus doubly-linked pointers."""

    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """Fixed-capacity LRU cache with O(1) get and put."""

    def __init__(self, capacity):
        if capacity < 0:
            raise ValueError("capacity must be non-negative")
        self.capacity = capacity
        self._nodes = {}  # key -> _Node
        self._head = _Node(None, None)  # most-recently-used sentinel
        self._tail = _Node(None, None)  # least-recently-used sentinel
        self._head.next = self._tail
        self._tail.prev = self._head

    def __len__(self):
        return len(self._nodes)

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_head(self, node):
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    def _move_to_head(self, node):
        self._remove(node)
        self._add_to_head(node)

    def get(self, key):
        """Return the value for `key`, or -1 if absent; marks it used."""
        node = self._nodes.get(key)
        if node is None:
            return -1
        self._move_to_head(node)
        return node.value

    def put(self, key, value):
        """Insert or update `key`; evicts the least recently used if full."""
        node = self._nodes.get(key)
        if node is not None:
            node.value = value
            self._move_to_head(node)
            return
        node = _Node(key, value)
        self._nodes[key] = node
        self._add_to_head(node)
        if len(self._nodes) > self.capacity:
            evicted = self._tail.prev
            self._remove(evicted)
            del self._nodes[evicted.key]

    def keys_most_recent_first(self):
        """Keys ordered from most to least recently used (for testing)."""
        keys = []
        node = self._head.next
        while node is not self._tail:
            keys.append(node.key)
            node = node.next
        return keys


def _test_classic_sequence():
    # The textbook example: capacity 2.
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1  # 1 becomes most recent; 2 is now LRU
    cache.put(3, 3)  # evicts 2
    assert cache.get(2) == -1
    cache.put(4, 4)  # evicts 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def _test_update_keeps_capacity():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)  # update: no eviction, "a" becomes most recent
    assert len(cache) == 2
    assert cache.get("a") == 10
    cache.put("c", 3)  # evicts "b", the least recently used
    assert cache.get("b") == -1
    assert cache.get("c") == 3


def _test_recency_order():
    cache = LRUCache(3)
    cache.put(1, "x")
    cache.put(2, "y")
    cache.put(3, "z")
    assert cache.keys_most_recent_first() == [3, 2, 1]
    cache.get(1)  # reading 1 refreshes it
    assert cache.keys_most_recent_first() == [1, 3, 2]
    cache.put(4, "w")  # evicts 2
    assert cache.keys_most_recent_first() == [4, 1, 3]
    assert cache.get(2) == -1


def _test_edge_cases():
    # Capacity 1: every new key evicts the previous one.
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == -1
    assert cache.get(2) == 2
    assert len(cache) == 1

    # Capacity 0 holds nothing.
    cache = LRUCache(0)
    cache.put(1, 1)
    assert cache.get(1) == -1
    assert len(cache) == 0

    # Missing keys and negative capacity.
    cache = LRUCache(2)
    assert cache.get("nope") == -1
    try:
        LRUCache(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative capacity should raise ValueError")


if __name__ == "__main__":
    _test_classic_sequence()
    _test_update_keeps_capacity()
    _test_recency_order()
    _test_edge_cases()
    print("All LRU cache self-tests passed.")
