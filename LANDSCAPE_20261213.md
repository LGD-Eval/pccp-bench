# 同类工作复核（2026-12-13）：没有新增同型对象，但有三处必须写清的边界

> 本文是 `LANDSCAPE_20261126.md` 的**增量复核**，不替换它。两份一起读。
> 检索面：PubMed / npj Digital Medicine / Radiology: AI / FDA CDRH 公开文件 / GitHub / 通用网页。
> 关键词：`predetermined change control plan`、`PCCP`、`change control benchmark`、`PCCP benchmark dataset`。
> 读于 2026-12-13。本轮 live：`main = a01641cf`，`verify-archive` 成功（2026-12-11T12:57Z）。

## 1. 结论（不许升级）

- 在**这个**检索面内，仍未找到第二个“可复跑 + 字节可验 + 公开内部分歧”的 PCCP 判定台。同型对象数为 **0（除本仓）**。
- 这句话的意思只是“在这组查询与这几个库里没找到”，**不是**“世界上没有”。

## 2. 五个对象仍然成立（2026-11-26 结论未变）

| 对象 | 它强于我们的地方 | 它没有的 |
|---|---|---|
| AEGIS（npj Digital Medicine 9:789） | 20,336 名患者、11 轮迭代；四类决策 + 独立 PMS ALARM 复合态；有构造的漂移场景 | 开放基准与逐条可下载数据 |
| RSNA / Radiology: AI（`10.1148/ryai.260385`） | 170 台 PCCP 器械、1,080 条决策；两名独立观察者 **ICC 0.93**；文档 8 分制均值 5/8 | 不发布逐条标签与判据，外部无法复现那 1,080 条 |
| IntuitionLabs 成熟度记分（2026-09） | 跨厂商产品面五态记分；口径对齐 FDA/Health Canada/MHRA 五原则 | 问卷制，不可复跑 |
| arXiv 2607.19020《Audit Before You Update》 | 真实 ICU 队列、预设非劣界 0.015 AUROC、归因稳定性度量 | 无 PCCP 标签体系，贡献是方法不是基准 |
| **新增** SGS（2026-12-09） | 全 panel PCCP 科别分布：心血管 / 放射 / 微生物占近七成 | 行业统计，不是判定台；不提供可跑对象 |

## 3. 必须同时说的三条边界

1. **κ 是“没有人”，不是“没有工具”**。`annotation/kappa.py` v1.2 本轮在本地实跑 `--selftest`：**9/9，exit 0**（2026-12-13，Python 3.13）。但 37 道候选题上的四分类 κ **0.3695**、二分类 37/37 零分歧，是**我方 vs 引擎**的构造性数字；第二**人类**标注者仍为 0。引用这组数时必须写“非人-人 κ”。
2. **69 条是 AI 子集**。FDA 专题页 240 台为全 panel；我们的 69 条只标“清关信里是否含 PCCP”，**不含变更文本**，且不计入 42 题分数。
3. **隐藏集是哈希承诺，不是逐字节可验**。公开足够验证答案就等于公开答案，这是结构性取舍，不是疏漏。

## 4. 本轮顺带发现的一处文档漂移

`README.md` 的工具行仍写 “`annotation/kappa.py`：… 空跑自测（`--selftest` 3/3）”，而代码与本轮实跑都是 **9/9**（`annotation/KAPPA_v12_RESULT.md` 亦写 9/9）。两处数不一致，按“最小改动”原则，本页只记录差异、不改 README；建议下一次改 README 时一并更正。

## 5. 本轮复核对表述的影响

- 可以说：“在这个检索面内，没有找到同型判定台；PCCP-Bench 是其中之一（唯一一个被我们找到的）。”
- 不可以说：最先进 / 业界第一 / 已获认可 / 已被引用。
- 规模与独立性上，AEGIS 与 RSNA 都强于我们——这两条必须在同一段里出现。

## 6. 复核命令（只列本轮真跑过或来自 README 原文的）

```
python bench.py --submit adapter_reference.py   # README 原文；期望 exact public=0.9688 masked=0.9688（本轮未跑：需完整仓）
python bench.py --commit-check                  # README 原文；10 条隐藏题承诺（本轮未跑）
python annotation/kappa.py --selftest           # 本轮实跑：9/9，exit 0（仅下载单文件即可）
```

外部对照件是网页，无法离线复算；本页只保证“读的是哪一页、哪天读的”。
