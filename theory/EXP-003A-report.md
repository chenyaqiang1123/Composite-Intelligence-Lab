# EXP-003A — Exhaustive finite-state interface experiment

Executed 2026-12-17 with the JavaScript experiment logic. Reproduce with Node.js: node experiments/exp003a.mjs > regenerated.json. The checked-in JSON is the exact generated data; assertions passed in the execution environment. No real models or measured FLOPs.

Uniform 8-bit source, all 256 states; budgets 0–8 bits, fixed-length noiseless messages, zero-fill decoder. Tasks: exact state, top three bits, parity. Six interfaces: no message, low-bit prefix, task-aware answer bits, stale (bitwise complement), independent shuffled source (all 65,536 pairs), full observation reference. Reference is explicitly infeasible when budget <8. 162 configurations. No sampling uncertainty for this finite population.

At 3 bits: full recovery prefix and task-aware 3.125%; local prefix 12.5%, task-aware 100%, stale 0%, shuffled 12.5%; parity prefix 50%, task-aware 100%, stale 100%, shuffled 50%. Stale parity is invariant under complement of 8 bits; stale messages are not universally harmful. Full-state bound attained across all budgets.

Limitations: task-aware encoder computes task answer at source, not a realistic learned state adapter; prefix uses low bits by construction, not a fair comparison of natural language versus structured interfaces. Only communication bits are controlled, not total compute, energy, latency or encoder training. Shuffled control is exhaustive independent pairing, not a real temporal trace. No claim of cross-scale predictive validity. Next: tasks with receiver-private information and matched sender/receiver work, then real model interfaces and preregistered holdouts.

CC BY 4.0.
