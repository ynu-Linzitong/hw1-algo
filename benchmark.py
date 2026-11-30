# -*- coding: utf-8 -*-
"""
benchmark.py — 性能对照实验（HW1 核心素材）
课程：人工智能程序设计与实践（2026 秋）· HW1 算法实验报告

内容：对 n = 1000/2000/4000/8000 的随机整数数组，分别用
     ① 自己实现的冒泡排序（O(n^2)）
     ② 合并排序（O(n log n)）
     ③ Python 内置 sorted()（Timsort）
计时（timeit，每档 3 次取均值），输出对照表并写入 results/benchmark_results.csv。
运行：python benchmark.py
"""
import csv
import os
import random
import timeit

from merge_sort import merge_sort

SIZES = [1000, 2000, 4000, 8000]
REPEAT = 3


def bubble_sort(nums):
    """冒泡排序：O(n^2)，用来对照「坏算法」的增长曲线。"""
    n = len(nums)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:             # 本轮无交换说明已有序，提前收工
            break
    return nums


def make_array(n):
    """生成长度 n 的随机整数数组（每档数据相互独立）。"""
    return [random.randint(0, 100000) for _ in range(n)]


def main():
    random.seed(2026)
    rows = []
    prev = None

    print(f"{'n':>6}  {'冒泡(s)':>10}  {'合并(s)':>10}  {'sorted(s)':>10}  "
          f"{'冒泡/合并':>10}  {'合并/sorted':>12}")
    print("-" * 76)

    for n in SIZES:
        arr = make_array(n)         # 每档重新生成，避免「拿排好的数组再排」
        # arr[:] 传副本：排序是原地操作，不拷贝的话第二遍面对的就是有序数组
        t_b = timeit.timeit(lambda: bubble_sort(arr[:]), number=REPEAT) / REPEAT
        t_m = timeit.timeit(lambda: merge_sort(arr[:]), number=REPEAT) / REPEAT
        t_s = timeit.timeit(lambda: sorted(arr[:]), number=REPEAT) / REPEAT

        row = {"n": n, "bubble_s": round(t_b, 6), "merge_s": round(t_m, 6),
               "sorted_s": round(t_s, 6), "bubble_div_merge": round(t_b / t_m, 2),
               "merge_div_sorted": round(t_m / t_s, 2),
               "bubble_x": "", "merge_x": ""}
        if prev:
            row["bubble_x"] = round(t_b / prev[0], 2)
            row["merge_x"] = round(t_m / prev[1], 2)
        rows.append(row)
        prev = (t_b, t_m, t_s)

        print(f"{n:>6}  {t_b:>10.4f}  {t_m:>10.4f}  {t_s:>10.6f}  "
              f"{t_b/t_m:>9.1f}x  {t_m/t_s:>11.1f}x")
        if row["bubble_x"] != "":
            print(f"  ↑ n 翻倍：冒泡 ×{row['bubble_x']}（理论 ×4）  "
                  f"合并 ×{row['merge_x']}（理论 ≈×2）")

    os.makedirs("results", exist_ok=True)
    path = os.path.join("results", "benchmark_results.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n结果已写入 {path}（timeit 每档 {REPEAT} 次取均值，数据为本次真实运行结果）")


if __name__ == "__main__":
    main()
