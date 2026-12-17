# 13 · Five features in two dimensions

**五个特征，两个维度**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#13) · Python 3.12 · Standard library · 标准库

档案系统给每份文件打五种标签，却只能存两个数。假如一份文件通常只有一个标签，哪种压缩方法最省损失？

An archive assigns five tags to a document and stores just two numbers. If most documents carry a single tag, how much information can those two numbers preserve?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO weighted_loss`。五个独立二元特征各以概率 p 出现。将恰有 m 个激活的这个具体模式的损失乘上它的概率。 将 `todo("weighted_loss")` 替换为你的表达式。

Find `# TODO weighted_loss` in `lab.py`. Five independent binary features each activate with probability p. Weight the loss of this particular pattern with m active features by its probability. Replace `todo("weighted_loss")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

哪两个相邻的稀疏度使较优的编码发生了交换？

Between which adjacent probabilities does the preferred encoding change?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
