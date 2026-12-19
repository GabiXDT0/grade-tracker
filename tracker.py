import json
from pathlib import Path

DATA_FILE = Path("grades.json")


def load_grades() -> dict[str, list[float]]:
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_grades(data: dict[str, list[float]]) -> None:
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def add_grade(subject: str, grade: float) -> None:
    data = load_grades()
    data.setdefault(subject, []).append(grade)
    save_grades(data)


def show_summary() -> None:
    data = load_grades()
    if not data:
        print("No grades yet.")
        return
    for subject, grades in data.items():
        avg = sum(grades) / len(grades)
        print(f"{subject}: {grades} | avg: {avg:.2f}")


if __name__ == "__main__":
    add_grade("Math", 9.5)
    add_grade("Computer Science", 10.0)
    show_summary()
