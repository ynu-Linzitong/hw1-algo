# -*- coding: utf-8 -*-
"""
plot_charts.py — 用 benchmark 的真实结果画两张图（报告用）
运行：python benchmark.py && python plot_charts.py
输出：figures/fig1_time_vs_n.png、figures/fig2_doubling_factor.png
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial"]
plt.rcParams["axes.unicode_minus"] = False

CSV_PATH = os.path.join("results", "benchmark_results.csv")


def load():
    with open(CSV_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = [int(r["n"]) for r in rows]
    b = [float(r["bubble_s"]) for r in rows]
    m = [float(r["merge_s"]) for r in rows]
    s = [float(r["sorted_s"]) for r in rows]
    return n, b, m, s, rows


def fig1(n, b, m, s):
    plt.figure(figsize=(7.2, 4.4), dpi=160)
    plt.plot(n, b, "o-", label="冒泡排序 O(n²)", linewidth=2)
    plt.plot(n, m, "s-", label="合并排序 O(n log n)", linewidth=2)
    plt.plot(n, s, "^-", label="内置 sorted()（Timsort）", linewidth=2)
    plt.xlabel("数据规模 n")
    plt.ylabel("平均耗时（秒，对数刻度）")
    plt.title("三种排序的耗时随 n 的增长（n 每次翻倍，2026 秋实测）")
    plt.yscale("log")
    plt.grid(alpha=0.3, which="both")
    plt.legend()
    for xi, yi in zip(n, b):
        plt.annotate(f"{yi:.3f}s", (xi, yi), textcoords="offset points",
                     xytext=(0, 8), ha="center", fontsize=8)
    plt.tight_layout()
    os.makedirs("figures", exist_ok=True)
    plt.savefig("figures/fig1_time_vs_n.png")
    plt.close()


def fig2(n, rows):
    labels = [f"{n[i-1]}→{n[i]}" for i in range(1, len(n))]
    bx = [float(r["bubble_x"]) for r in rows[1:]]
    mx = [float(r["merge_x"]) for r in rows[1:]]

    x = range(len(labels))
    width = 0.36
    plt.figure(figsize=(7.2, 4.2), dpi=160)
    plt.bar([i - width / 2 for i in x], bx, width, label="冒泡排序实测倍数")
    plt.bar([i + width / 2 for i in x], mx, width, label="合并排序实测倍数")
    plt.axhline(4, color="red", linestyle="--", linewidth=1.2, label="理论 ×4（O(n²)）")
    plt.axhline(2, color="green", linestyle="--", linewidth=1.2, label="理论 ×2（O(n log n)）")
    plt.xticks(list(x), labels)
    plt.ylabel("n 翻倍后的耗时倍数")
    plt.title("n 翻倍时耗时放大倍数：冒泡≈×4，合并≈×2")
    plt.legend(fontsize=9)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("figures/fig2_doubling_factor.png")
    plt.close()


if __name__ == "__main__":
    n, b, m, s, rows = load()
    fig1(n, b, m, s)
    fig2(n, rows)
    print("图已生成：figures/fig1_time_vs_n.png, figures/fig2_doubling_factor.png")
