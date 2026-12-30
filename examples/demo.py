import argparse
from pathlib import Path

from core.benchmark import Benchmark
from core.runner import Runner


def strategy_a(question):
    mapping = {
        "What is the capital of France?": "Paris",
        "What is the capital of Spain?": "Madrid",
        "What is the capital of Germany?": "Berlin"
    }
    return mapping.get(question, "Unknown")


def strategy_b(question):
    mapping = {
        "What is the capital of France?": "Paris, France",
        "What is the capital of Spain?": "Madrid",
        "What is the capital of Germany?": "Munich"
    }
    return mapping.get(question, "Unknown")


def main():
    parser = argparse.ArgumentParser(description="Compare two strategies on a dataset.")
    parser.add_argument("dataset", nargs="?", type=Path,
                        default=Path(__file__).with_name("capitals.json"))
    args = parser.parse_args()
    try:
        benchmark = Benchmark.from_file(args.dataset)
    except (OSError, TypeError, ValueError, ImportError) as exc:
        parser.error(str(exc))

    runner = Runner()
    runner.add_strategy("strategy_a", strategy_a)
    runner.add_strategy("strategy_b", strategy_b)

    results = runner.run(benchmark)

    for strategy, result in results.items():
        print(f"\n{strategy} accuracy: {result['accuracy']:.2f}")
        for row in result["details"]:
            print(row)


if __name__ == "__main__":
    main()
