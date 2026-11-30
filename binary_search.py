# -*- coding: utf-8 -*-
"""
binary_search.py — 二分查找（减治）与「前提被破坏」实验
课程：人工智能程序设计与实践（2026 秋）· HW1 算法实验报告
运行：python binary_search.py
"""
import random


def binary_search(rates, target):
    """在升序数组 rates 中查找 target。

    返回 (下标, 比较次数)；未找到返回 (-1, 比较次数)。
    前提：rates 必须升序——前提被破坏时，结果不可预测。
    """
    low, high = 0, len(rates) - 1
    count = 0
    while low <= high:
        count += 1
        mid = (low + high) // 2
        if rates[mid] == target:
            return mid, count
        elif rates[mid] < target:   # 中间值偏小：左半段整体不可能，砍掉
            low = mid + 1
        else:                       # 中间值偏大：右半段整体不可能，砍掉
            high = mid - 1
    return -1, count


def main():
    # 造一张 1024 档升序模拟利率表，并把 3.75 显式放进去
    random.seed(42)
    base = [round(random.uniform(0.5, 6.0), 2) for _ in range(1023)]
    rates = sorted(base + [3.75])
    assert len(rates) == 1024

    idx, cnt = binary_search(rates, 3.75)
    print(f"1024 档升序利率表，目标 3.75%：下标 {idx}，比较 {cnt} 次（log2(1024)=10，应 ≤10）")

    idx2, cnt2 = binary_search(rates, 6.66)   # 6.66 超出表格上限 6.00，必然不存在
    print(f"查找表中不存在的 6.66%：返回 {idx2}，比较 {cnt2} 次（未找到也应在 ≤11 次内结束）")

    # 🧪 故意实验：破坏「有序」前提
    print("\n--- 故意实验：传入未排序数组 ---")
    for trial in range(3):
        unsorted = rates[:]
        random.shuffle(unsorted)
        idx3, cnt3 = binary_search(unsorted, 3.75)
        if idx3 == -1:
            print(f"第 {trial+1} 次：返回 -1（明明存在却找不到），比较 {cnt3} 次")
        else:
            hit = unsorted[idx3] == 3.75
            print(f"第 {trial+1} 次：返回下标 {idx3}，值 {unsorted[idx3]}，"
                  f"恰好等于目标? {hit}，比较 {cnt3} 次")


if __name__ == "__main__":
    main()
