import re
from pathlib import Path

# --- 1. Прогресс по tasks.md ---
files = [
    Path("tasks.md"),
    Path("tasks/russian/tasks.md"),
    Path("tasks/informatics/tasks.md"),
    Path("tasks/math/tasks.md"),
]

total_todo = 0
total_done = 0

print("=== Прогресс по задачам ===")
for f in files:
    if not f.exists():
        continue
    text = f.read_text(encoding="utf-8")
    todo = len(re.findall(r"- \[ \]", text))
    done = len(re.findall(r"- \[x\]", text))
    total_todo += todo
    total_done += done
    print(f"{f}: todo={todo}, done={done}")

total = total_todo + total_done
percent = (total_done / total * 100) if total else 0
print(f"\nИтого по задачам: todo={total_todo}, done={total_done}, прогресс={percent:.1f}%")

# --- 2. Прогресс по расписанию интенсива ---
intensive = Path("docs/winter-intensive.md")
if intensive.exists():
    text = intensive.read_text(encoding="utf-8")
    rows = re.findall(r"^\|\s*(\d{2}\.\d{2})\s*\|.*\|\s*\[( |x)\]\s*\|$", text, re.M)
    done_days = sum(1 for _, mark in rows if mark == "x")
    total_days = len(rows)
    print("\n=== Прогресс по интенсиву (1–8 января) ===")
    for date, mark in rows:
        status = "выполнено" if mark == "x" else "не выполнено"
        print(f"{date}: {status}")
    if total_days:
        print(f"\nДней выполнено: {done_days}/{total_days} "
              f"({done_days / total_days * 100:.1f}%)")
else:
    print("\nФайл docs/winter-intensive.md не найден.")
