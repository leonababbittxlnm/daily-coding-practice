# Day 21: Insertion Sort

插入排序：把列表分成已排序和未排序两部分，每次取未排序部分的第一个
元素，把它插入到已排序部分的正确位置。时间复杂度：最坏和平均 O(n²)，
已排序输入下最好 O(n)；它是稳定排序，对小规模或近乎有序的数据很高效。

## Run

```bash
python3 day-21/insertion_sort.py
```

## Self-test

脚本内置少量 `assert` 自测：空列表、单元素、已排序、逆序、重复元素、
负数和字符串排序，以及确认原列表不被修改。运行通过会打印
`All insertion sort self-tests passed.`。
