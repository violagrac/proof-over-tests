# Proof Over Tests

Measure how many seeded pricing defects survive an example suite and a property-based suite.

## Run locally

Python 3.9 or later. No API keys or external services required.

```sh
python3 main.py
python3 -m unittest -v
```

## Try a test suite

Ask a model or teammate for test cases as JSON rows of `[price_in_cents, discount_percent, expected_cents]`. Save them in cases.json and run `python3 main.py --examples cases.json`. Use nonnegative integer cents and integer percentages from 0 to 100. The program reads data only.

The reference rounds the final discounted price down. The property suite enumerates 30,401 input pairs and checks a rounding inequality and monotonicity. A failing mutant includes its first counterexample as input cents, percent and actual output. The score is the fraction of the five hand-written mutants detected.

The bundled one-example baseline is deliberately weak. This finite experiment does not prove correctness for arbitrary prices or measure any model's overall ability.

## Reproduce the demo

The output below comes from the bundled synthetic examples.

```text
{"score": 0.2, "killed": {"no_discount": [100, 20, 100]}, "survived": ["early_rounding", "ceiling", "full_discount_boundary", "small_orders"]}
{"score": 1.0, "killed": {"no_discount": [1, 1, 1], "early_rounding": [1, 0, 0], "ceiling": [1, 1, 1], "full_discount_boundary": [1, 100, 1], "small_orders": [1, 1, 1]}, "survived": []}
```
