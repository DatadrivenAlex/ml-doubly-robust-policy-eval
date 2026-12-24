# Doubly Robust Policy Evaluation

Evaluate a binary-action decision policy from synthetic bandit logs.

## How it works

Return both direct-method and doubly robust estimates. For each example, add a propensity-weighted residual only when the logged action matches the proposed action.

## Run the demo

Requires Python 3.11+ and no third-party packages.

```sh
python demo.py
python -m unittest -v
```

Expected demo output:

```text
direct=0.50; DR=1.00; matched=1
```

## Scope

Educational offline demo with synthetic examples. No external services, real user data, or live model calls. This deterministic-policy demo assumes logged probabilities are correct and there is support for the target action. It does not fit the nuisance models, estimate uncertainty, or validate causal assumptions.
