from pathlib import Path

import pytest

from core.benchmark import Benchmark
from core.runner import Runner

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


@pytest.mark.parametrize("extension", ["json", "yaml"])
def test_example_dataset_runs_in_file_order(extension):
    if extension == "yaml":
        pytest.importorskip("yaml")
    benchmark = Benchmark.from_file(EXAMPLES / f"capitals.{extension}")
    assert [case.expected for case in benchmark.cases] == ["Paris", "Madrid", "Berlin"]
    runner = Runner()
    runner.add_strategy("constant", lambda question: "Paris")
    assert runner.run(benchmark)["constant"]["accuracy"] == 1 / 3


def test_requires_list(tmp_path):
    path = tmp_path / "input.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(TypeError, match="list"):
        Benchmark.from_file(path)


@pytest.mark.parametrize("content", ['[null]', '[{"question":"Q"}]',
                                     '[{"question":1,"expected":"A"}]'])
def test_invalid_dataset_shape(tmp_path, content):
    path = tmp_path / "input.json"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match="Case 1"):
        Benchmark.from_file(path)


def test_unknown_format(tmp_path):
    with pytest.raises(ValueError, match="format"):
        Benchmark.from_file(tmp_path / "cases.csv")
