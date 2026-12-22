# Day 22: Selection Sort

选择排序：把列表分成已排序和未排序两部分，每次从未排序部分找出最小的
元素，把它放到已排序部分的末尾。时间复杂度：最好、最坏和平均都是
O(n²)，因为每次都要完整扫描剩余元素找最小值；它交换次数少（最多 n-1
次），但不稳定——相等元素的相对顺序可能被交换打乱。

## Run

```bash
python3 day-22/selection_sort.py
```

## Self-test

脚本内置少量 `assert` 自测：空列表、单元素、已排序、逆序、重复元素、
负数和字符串排序，以及确认原列表不被修改。运行通过会打印
`All selection sort self-tests passed.`。
