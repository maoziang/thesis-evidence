# Thesis Evidence

一个面向中文工程与计算机学位论文的 Codex Skill。适合手头已有代码、实验表和运行记录，却还没把它们组织成一篇论文的研究者。

它从三个问题入手：**原方法在什么情况下失效？你的改动为什么可能奏效？哪一组证据能说明它确实有效？** 用这条线组织目录、方法、对比实验与结论。院校模板由使用者提供，Skill 负责把内容和证据放到合适的位置。

| 写作难点 | Skill 帮你完成的事 |
|---|---|
| 做了不少工作，章节像开发流水账 | 从实际需求倒推研究问题，为每项改进配上机制、基线、结果和适用范围。 |
| 模型精度、检索命中和调控效果混在一起 | 逐层选择指标，把同口径对比、消融、软件运行记录及现场结果分别交代清楚。 |
| 有论文题录，拿不准是否真的支撑正文 | 回到出版物原文核对实验对象、图表和条件，记录哪些表述需要缩小范围。 |
| 架构图和系统截图集中在最后几页 | 在技术设计处呈现真实输入、模块关系、执行回执和界面结果，并检查最终 PDF 的可读性。 |

## 安装与使用

在装有 GitHub Skill 安装器的 Codex 中，发送下面这句话：

> 请使用 skill-installer，从 GitHub 仓库 maoziang/thesis-evidence 安装 skills/thesis-evidence。

也可以下载或克隆本仓库，把整个 [skills/thesis-evidence](skills/thesis-evidence) 子目录复制到个人 Codex skills 目录。默认安装结果应为 `~/.codex/skills/thesis-evidence/SKILL.md`。已有同名自定义版本时先保留副本。重新打开 Codex 会话后可以这样使用：

> 用 $thesis-evidence 审阅我的实验章节。先复核主表里样本数和基线，再找出正文中缺少对照支撑的提升结论，按原稿措辞作最小修改。

> 用 $thesis-evidence 把这次改进写成方法与实验两节。我提供旧版和新版的实验表、代码差异和系统截图。请解释为什么要改，再用同一批记录检验效果。

## 先看一个可复算的例子

[六行虚构测温记录](skills/thesis-evidence/examples/paired.csv)里，五行有实测值，只有三行还能同时找到两种方法的预测。在这三行上，平均绝对误差从 **1.67 °C 降至 1.00 °C**。随附脚本可复算这个 40.00% 的降幅，也能发现重复目标、无效数值和没有可比样本的情况。[查看完整算例与示范段落](skills/thesis-evidence/examples/worked-example.md)

## 内容导航

- [写作入口与审稿流程](skills/thesis-evidence/SKILL.md)
- [研究问题、章节衔接与摘要](skills/thesis-evidence/references/chapters.md)
- [实验取证、消融与引文核查](skills/thesis-evidence/references/evidence.md)
- [技术图、系统截图与逐章复核](skills/thesis-evidence/references/figures-review.md)

写作指南本身可独立阅读。复现实例需要 Python 3.8 或以上，无需额外依赖。
