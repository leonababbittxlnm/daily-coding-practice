# Day 17: Quick Sort

快速排序：选中间元素作 pivot，把列表分成小于 pivot、等于 pivot、大于
pivot 三部分，对小于和大于的两部分递归排序后拼接。平均时间复杂度
O(n log n)；用中间元素作 pivot 可以避免已排序输入下的最坏情况。

## Run

```bash
python3 day-17/quick_sort.py
```

## Self-test

脚本内置少量 `assert` 自测：空列表、单元素、已排序、逆序、重复元素、
负数和字符串排序，以及确认原列表不被修改。运行通过会打印
`All quick sort self-tests passed.`。
