# Composite Intelligence Lab (CIL) | 复合智能实验室

**Beyond Scaling Models, Scaling Intelligence through Organization.**

研究资源约束下的多尺度智能组织规律，探索从参数、网络模块到独立模型与智能体的能力分解、共享、激活、组合、融合与演化。

## Research question | 核心科学问题
When does intelligent organization improve independently evaluated task utility under matched resource constraints? We do not assume composition always wins.

## v0.1 — EXP-001
Paired synthetic Monte Carlo, 10,000 tasks per condition, seed 42. General-only, routed specialist, and imperfect verification with general fallback. Costs and latencies are arbitrary units; model accuracies are stipulated, not measured. The verifier is simulated using ground truth and is not deployable.

Run:
```sh
python experiment.py
python -m unittest discover -s tests -v
```

Python 3.10+, standard library. Software: MIT. Research documents: CC BY 4.0 (see theory directory in subsequent releases).
