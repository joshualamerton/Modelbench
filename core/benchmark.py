import json
from pathlib import Path


class BenchmarkCase:
    def __init__(self, question, expected):
        self.question = question
        self.expected = expected


class Benchmark:
    def __init__(self):
        self.cases = []

    def add_case(self, question, expected):
        self.cases.append(BenchmarkCase(question, expected))

    @classmethod
    def from_file(cls, path):
        """Load a list of question/expected string pairs from JSON or YAML."""
        path = Path(path)
        suffix = path.suffix.lower()
        if suffix == ".json":
            rows = json.loads(path.read_text(encoding="utf-8"))
        elif suffix in {".yml", ".yaml"}:
            try:
                import yaml
            except ImportError as exc:
                raise ImportError("Install PyYAML to load YAML datasets") from exc

            try:
                rows = yaml.safe_load(path.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                raise ValueError(f"Invalid YAML in {path}") from exc
        else:
            raise ValueError(f"Unsupported dataset format: {suffix}")

        if not isinstance(rows, list):
            raise TypeError("A dataset must be a list of cases")

        benchmark = cls()
        for index, row in enumerate(rows, start=1):
            if not isinstance(row, dict) or not all(
                isinstance(row.get(key), str) for key in ("question", "expected")
            ):
                raise ValueError(f"Case {index} needs string question and expected fields")
            benchmark.add_case(row["question"], row["expected"])
        return benchmark
