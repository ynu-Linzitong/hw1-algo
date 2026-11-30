# hw1-algo

《人工智能程序设计与实践》2026 秋 · HW1：算法实验报告（复杂度与分治）

## 文件清单

| 文件 | 说明 |
|---|---|
| `merge_sort.py` | 合并排序，分解-解决-合并三段中文注释 + 递归深度统计 |
| `binary_search.py` | 二分查找（1024 档利率表）+「未排序翻车」实验 |
| `benchmark.py` | 冒泡 / 合并 / sorted 三方计时，输出对照表并写 CSV |
| `plot_charts.py` | 读 CSV 出两张报告用图 |
| `hw1-report.md` | 实验报告（按 HW1 模板六段结构） |
| `AI_USAGE.md` | AI 使用记录（指令原文 + 验证过程） |
| `results/benchmark_results.csv` | benchmark 原始数据 |
| `figures/fig1_time_vs_n.png` | 耗时随 n 增长（对数纵轴） |
| `figures/fig2_doubling_factor.png` | n 翻倍时的耗时倍数 vs 理论线 |

## 运行（可复现）

```bash
python merge_sort.py      # 检查点 1
python binary_search.py   # 检查点 2 + 未排序翻车实验
python benchmark.py       # 检查点 3，生成 results/benchmark_results.csv
python plot_charts.py     # 生成 figures/*.png
```

依赖：Python 3.10+，`matplotlib`（仅画图需要）。

## 检查点结论

- `merge_sort([8,3,5,1,9,2])` → `[1, 2, 3, 5, 8, 9]`，8000 元素递归深度 13（⌈log₂8000⌉）
- 1024 档利率表查 3.75%：比较 9 次命中（≤10）
- n 翻倍：冒泡 ×4.32/×3.86/×4.40（理论 ×4），合并 ×2.22/×2.04/×2.29（理论 ≈×2）
- n=8000：合并比冒泡快 178.7 倍
