from pathlib import Path
import sys


def is_safe(report: list[int]) -> bool:
    if len(report) < 2:
        return True

    first_diff = report[1] - report[0]
    if first_diff == 0 or abs(first_diff) > 3:
        return False

    direction = 1 if first_diff > 0 else -1

    for previous, current in zip(report, report[1:]):
        diff = current - previous
        if diff == 0 or abs(diff) > 3:
            return False
        if (diff > 0) != (direction > 0):
            return False

    return True


def solve_part_1(reports: list[list[int]]) -> int:
    return sum(1 for report in reports if is_safe(report))


def is_safe_with_dampener(report: list[int]) -> bool:
    if is_safe(report):
        return True

    for index in range(len(report)):
        dampened_report = report[:index] + report[index + 1 :]
        if is_safe(dampened_report):
            return True

    return False


def solve_part_2(reports: list[list[int]]) -> int:
    return sum(1 for report in reports if is_safe_with_dampener(report))


def parse_reports(text: str) -> list[list[int]]:
    return [
        [int(level) for level in line.split()]
        for line in text.splitlines()
        if line.strip()
    ]


def run_tests() -> None:
    example_reports = parse_reports(
        """7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9"""
    )

    assert is_safe([7, 6, 4, 2, 1])
    assert is_safe([1, 3, 6, 7, 9])
    assert not is_safe([1, 2, 7, 8, 9])
    assert not is_safe([1, 3, 2, 4, 5])
    assert solve_part_1(example_reports) == 2
    assert is_safe_with_dampener([1, 3, 2, 4, 5])
    assert is_safe_with_dampener([8, 6, 4, 4, 1])
    assert solve_part_2(example_reports) == 4


def read_input() -> str:
    input_path = Path("input.txt")
    if input_path.exists():
        return input_path.read_text()

    if not sys.stdin.isatty():
        stdin_text = sys.stdin.read()
        if stdin_text.strip():
            return stdin_text

    return ""


def main() -> None:
    run_tests()

    text = read_input()
    if not text.strip():
        print("No input provided.")
        return

    reports = parse_reports(text)
    print(f"Part 1: {solve_part_1(reports)}")
    print(f"Part 2: {solve_part_2(reports)}")


if __name__ == "__main__":
    main()
