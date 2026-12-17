# Composite Intelligence Lab (CIL) | 复合智能实验室

**Beyond Scaling Models, Scaling Intelligence through Organization.**

超越模型规模扩展，通过智能组织实现系统智能扩展。

## Vision | 研究愿景
Explore resource-constrained multi-scale intelligence organization from parameters and neural modules to independent models and agents. Study specialization, sharing, activation, composition, fusion and evolution through falsifiable, reproducible experiments.

研究资源约束下的多尺度智能组织规律，探索智能能力的分解、共享、激活、组合、融合与演化，不预设复合智能必然优于单体智能。

## Research scope | 研究范围
- Parameter: LoRA, model merging.
- Network: MoE, MTL, sparse activation.
- Module: modular deep learning, module routing.
- Model: model routing, cascades, speculative decoding.
- Agent: task graphs, multi-agent collaboration, shared memory.

## Research & engineering | 理论与工程
Develop a predictive theory of organizational gains and limits; implement capability profiling, budget-aware routing, state sharing and independent evaluation. Cross-scale transfer is an open hypothesis.

## Experiments
- EXP-001 (v0.1): paired synthetic baseline; 10,000 tasks per condition.
- EXP-002 (v0.2): 27 combinations of cost ceiling, common-shock mixing and coordination overhead, ten seeds and 5000 tasks per seed. See [RFC-002](theory/RFC-002.md).
- Next: real model calls, repeated single-model controls, independent executable evaluation, matched resource budgets and held-out task families.

Both existing experiments are simulations, not empirical measurements of actual models. No equal-spend or equal-FLOP claim is made. Negative results must be retained.

## Reproduce
Python 3.10+, standard library.
```sh
python -m unittest discover -s tests -v
python experiment.py > results.json
python experiment002.py > results002.json
```

## Architecture boundary
CIL studies intelligence organization; ESI studies emergence and evolution; Computational State Theory Lab studies state semantics; AxiomOS studies execution and resources.

## License
Software: MIT. Research documents: CC BY 4.0.
