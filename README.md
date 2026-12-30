# ModelBench

![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Python](https://img.shields.io/badge/python-3.9+-blue)
![Status](https://img.shields.io/badge/build-experimental-orange)

ModelBench is a lightweight benchmarking harness for prompts, model strategies, and agent pipelines.

It allows developers to define benchmark cases, run multiple strategies, and compare outputs with simple scoring.

## Why this exists

Most AI developers test prompts and agent flows manually.

That makes it hard to:

- compare strategies consistently
- track regressions
- evaluate output quality
- repeat experiments

ModelBench provides a structured way to evaluate strategies over the same test set.

## Quick Start

```bash
git clone https://github.com/joshualamerton/Modelbench
cd Modelbench
python -m examples.demo
```

## Demo

The demo shows:

- a benchmark dataset with multiple questions
- two strategies competing on the same cases
- a scoring system
- printed benchmark results

## Datasets

The demo defaults to `examples/capitals.json`. To try another dataset, pass
a UTF-8 JSON file containing a list of cases. Each case must have string
`question` and `expected` fields:

```json
[{"question": "What is the capital of Spain?", "expected": "Madrid"}]
```

JSON uses only the standard library. For YAML (`.yaml` or `.yml`), use the same
list structure and install PyYAML. Quote answers such as numbers if needed
to keep them as strings.

```bash
python -m examples.demo examples/capitals.json
python -m pip install PyYAML
python -m examples.demo examples/capitals.yaml
```

Use `Benchmark.from_file(path)` to load the same cases in your own runner.

## Architecture

```mermaid
flowchart TB

A[Benchmark Cases]
B[Runner]
C[Strategy A]
D[Strategy B]
E[Scoring Engine]
F[Results]

A --> B
B --> C
B --> D
C --> E
D --> E
E --> F
```

## Repository Structure

```text
modelbench

README.md
LICENSE

docs
  architecture.md

core
  benchmark.py
  runner.py
  metrics.py

examples
  demo.py

tests
  test_basic.py
```

## Roadmap

Phase 1  
Exact-match benchmarking

Phase 2  
Semantic similarity scoring

Phase 3  
CLI and dataset loading

Phase 4  
Agent pipeline benchmarking

## License

Apache 2.0
