# EXP-003 — State interface and organization choice (draft protocol, not executed)

## Question
Does a measured state-interface effect improve out-of-sample prediction of organization utility at matched constraints? Can the prediction transfer across scales?

## Stages
A: deterministic tasks with known answers and controlled message bottlenecks; compare no message, text, structured representation and full source observation reference.
B: real LLM pairs; compare single strong model, repeated single-model sampling, text collaboration, structured collaboration, and published C2C/alignment baselines when compatible. Record actual token counts, bytes, model and adapter versions, wall time, memory, compute estimates and training costs. Do not compare API token counts as if they were FLOPs.
C: modular neural networks and agent workflows; independently defined task distributions with matched utility scales; freeze model and normalization on development scales, then test held-out scale. No direct claim of equivalence between tensors and messages.

## Controls
Same task IDs, source information, receiver checkpoint, evaluator and declared resource ceilings. Include no-transfer and shuffled-message controls; compare strong single-model and repeated-sampling baselines. Independent executable evaluator when possible. Never use gold answers to route or select outputs. Report abstention as unsuccessful. Interface reference can have negative signed loss. Separate quality effects at fixed resource limits from resource effects at fixed target quality.

## Analysis
Primary endpoint: paired mean policy regret relative to best evaluated feasible configuration on test tasks. Secondary endpoints: accuracy, bytes, compute, P50/P95 time, and cost-quality frontier. Split by task family, not random variants of same problem. Freeze predictor, hyperparameters and interface calibration before opening test outcomes. Bootstrap paired task-family units; report sample counts and uncertainty. Compare against constant policy, task-type router and scale-specific fitted model (with training-data access disclosed). Report no improvement and nontransfer as negative results. Threshold and sample size to be fixed in a separate preregistration before data collection; this document is a design, not preregistration.

## Acceptance gate
No claim of universal law. A transfer claim requires a held-out scale, independently scored outcomes, transparent matched constraints, uncertainty and improvement over declared baselines. If no reliable improvement, reject transfer claim for the tested domain and report limits. No real-model runs performed in this RFC.

CC BY 4.0.
