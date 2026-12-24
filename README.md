# 三种南极企鹅的形态性二型 | Palmer Penguins

阿德利与帽带企鹅的样本平均体重仅相差 27 g，雄雌平均体重差却相差 263 g（事后比较，Bonferroni 校正 p = 0.0122）。本项目比较三种企鹅的体重、鳍长、喙长和喙深。

[海报 PDF](poster.pdf) · [完整统计输出](results.txt) · [数据 CSV](raw/penguins.csv)

![三种企鹅的性二型海报初稿](preview.png)

## 分析

1. [体重分布](fig1.png)：方差不齐，采用 Welch ANOVA 和 Bonferroni 校正的 Welch 两两比较。
2. [物种与性别交互](fig2.png)：阿德利、帽带、巴布亚的雄性平均分别重 675、412、805 g，交互 p = 0.000197。
3. [鳍长校正](fig3.png)：共同斜率模型估计差异分别为 580、244、624 g。另用分组斜率模型在各物种平均鳍长处作敏感性分析。
4. [形态效应量](fig4.png)：Hedges’ g（雄减雌），按物种与性别分层重抽样 10,000 次，取 95% 百分位区间。排名仅描述点估计。

输出物种编码 0/1/2 依次为 Adelie、Chinstrap、Gentoo。组编码为 2 × 物种编码 + 性别（雌 0，雄 1）。观测研究，未调整岛屿、年份及潜在配对相关性，不作因果推断。

## 复现

在仓库根目录使用 Python 3.12、NumPy 2.3.5。绘图另需 Pillow 12.2.0、PyMuPDF 和 Windows 微软雅黑字体（其他平台需修改 poster.py 的字体路径）。在副本内运行，生成文件会覆盖同名输出。

```sh
python -I -X utf8 analysis.py raw/penguins.csv
python -I -X utf8 poster.py
```

第一步打印统计结果并生成 summary.npz；第二步生成插图、海报和预览。分析脚本校验原始 CSV 的 SHA-256，请保留原始换行符。

## 数据来源

[palmerpenguins](https://allisonhorst.github.io/palmerpenguins/)（Horst, Hill & Gorman，数据以 CC0 发布），经 [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/csv/palmerpenguins/penguins.csv) 获取。2007–2009 年，344 条记录中保留 333 条完整记录。数据许可仅指上游数据。

原始研究：Gorman KB, Williams TD, Fraser WR (2014). [Ecological Sexual Dimorphism and Environmental Variability within a Community of Antarctic Penguins](https://doi.org/10.1371/journal.pone.0090081). PLOS ONE 9(3): e90081.
