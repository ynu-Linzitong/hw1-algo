# -*- coding: utf-8 -*-
"""
merge_sort.py — 合并排序（分治三步完整实现）
课程：人工智能程序设计与实践（2026 秋）· HW1 算法实验报告
说明：严格按「分解 - 解决 - 合并」三段结构编写，含递归深度统计。
运行：python merge_sort.py
"""
import math
import random

# 记录递归最大深度（用于观察递归树深度是否 ≈ log2(n)）
_max_depth = 0


def merge_sort(nums, depth=0):
    """合并排序：分治思想的教科书实现。

    depth 只用于统计递归深度，不影响排序逻辑。
    """
    global _max_depth
    if depth > _max_depth:
        _max_depth = depth

    # 基准情形：0 或 1 个元素天然有序，直接返回（递归的「刹车」）
    if len(nums) <= 1:
        return nums

    # ---- 分解（Divide）：从中间一刀切成两半 ----
    mid = len(nums) // 2
    left, right = nums[:mid], nums[mid:]

    # ---- 解决（Conquer）：两个半段各自递归排序 ----
    left_sorted = merge_sort(left, depth + 1)
    right_sorted = merge_sort(right, depth + 1)

    # ---- 合并（Combine）：两个有序段双指针拼成一个有序段 ----
    return merge(left_sorted, right_sorted)


def merge(a, b):
    """双指针合并两个有序数组，时间 O(len(a)+len(b))。"""
    result, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:            # 谁小先放谁，保证稳定
            result.append(a[i]); i += 1
        else:
            result.append(b[j]); j += 1
    result.extend(a[i:])            # 残段本身有序，直接接上
    result.extend(b[j:])
    return result


def reset_depth():
    global _max_depth
    _max_depth = 0


def get_max_depth():
    return _max_depth


if __name__ == "__main__":
    # 检查点 1：对 [8,3,5,1,9,2] 排序，输出 [1, 2, 3, 5, 8, 9]
    data = [8, 3, 5, 1, 9, 2]
    print("原始数组:", data)
    print("排序结果:", merge_sort(data))
    print("递归最大深度:", get_max_depth())

    # 递归树深度验证：8000 元素应 ≈ ceil(log2(8000)) = 13
    reset_depth()
    big = [random.randint(0, 100000) for _ in range(8000)]
    merge_sort(big)
    print(f"8000 元素递归最大深度: {get_max_depth()} "
          f"(log2(8000) ≈ {math.log2(8000):.2f}，向上取整 13)")
