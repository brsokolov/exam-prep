#!/usr/bin/env python3
"""
Прогресс подготовки к экзаменам по GitHub Issues.

Требует:
  - установленный gh CLI
  - авторизацию: gh auth login
  - доступ к репозиторию (по умолчанию brsokolov/exam-prep)

Запуск:
  python scripts/check_progress.py
  python scripts/check_progress.py --repo brsokolov/exam-prep
  python scripts/check_progress.py --json
"""

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

DEFAULT_REPO = "brsokolov/exam-prep"
ID_RE = re.compile(r"\[((?:RUS|INF|MATH)-\d+)\]")

SUBJECT_BY_PREFIX = {
    "RUS": "Русский язык",
    "INF": "Информатика",
    "MATH": "Математика",
}


def run_gh(args, repo):
    """Запускает gh и возвращает распарсенный JSON."""
    cmd = ["gh"] + args + ["--repo", repo]
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.PIPE, text=True)
    except FileNotFoundError:
        print("Ошибка: gh CLI не установлен.", file=sys.stderr)
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Ошибка gh: {e.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    return json.loads(out)


def fetch_issues(repo):
    """Возвращает все issues (open + closed) с нужными полями."""
    fields = "number,title,state,labels,milestone,assignees,url"
    return run_gh(
        ["issue", "list", "--state", "all", "--limit", "500", "--json", fields],
        repo,
    )


def parse_issue(issue):
    """Извлекает ID задачи из заголовка."""
    m = ID_RE.search(issue.get("title", ""))
    task_id = m.group(1) if m else None
    prefix = task_id.split("-")[0] if task_id else None
    subject = SUBJECT_BY_PREFIX.get(prefix, "Другое")
    return {
        "id": task_id,
        "title": issue["title"],
        "state": issue["state"],
        "number": issue["number"],
        "url": issue["url"],
        "subject": subject,
        "labels": [l["name"] for l in issue.get("labels", [])],
        "milestone": (issue.get("milestone") or {}).get("title"),
    }


def summarize(issues):
    """Считает прогресс по предметам и общий."""
    by_subject = defaultdict(lambda: {"done": 0, "todo": 0, "issues": []})
    total_done = 0
    total_todo = 0

    for it in issues:
        if not it["id"]:
            continue  # issue без ID в заголовке пропускаем
        bucket = by_subject[it["subject"]]
        bucket["issues"].append(it)
        if it["state"] == "CLOSED":
            bucket["done"] += 1
            total_done += 1
        else:
            bucket["todo"] += 1
            total_todo += 1

    return by_subject, total_done, total_todo


def print_report(by_subject, total_done, total_todo):
    print("=== Прогресс по GitHub Issues ===\n")

    for subject in sorted(by_subject):
        data = by_subject[subject]
        total = data["done"] + data["todo"]
        pct = (data["done"] / total * 100) if total else 0
        bar_len = 20
        filled = int(bar_len * data["done"] / total) if total else 0
        bar = "█" * filled + "░" * (bar_len - filled)
        print(f"{subject}: {data['done']}/{total} ({pct:.1f}%)  {bar}")
        for it in sorted(data["issues"], key=lambda x: x["id"]):
            mark = "✔" if it["state"] == "CLOSED" else "•"
            print(f"  {mark} [{it['id']}] {it['title']}  (#{it['number']})")

    total = total_done + total_todo
    pct = (total_done / total * 100) if total else 0
    print(f"\nИтого: {total_done}/{total} закрыто ({pct:.1f}%)")
    print(f"Открыто: {total_todo}")


def main():
    parser = argparse.ArgumentParser(description="Прогресс по GitHub Issues")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="owner/repo")
    parser.add_argument("--json", action="store_true", help="вывод в JSON")
    args = parser.parse_args()

    issues = fetch_issues(args.repo)
    parsed = [parse_issue(i) for i in issues]
    by_subject, total_done, total_todo = summarize(parsed)

    if args.json:
        result = {
            "repo": args.repo,
            "total_done": total_done,
            "total_todo": total_todo,
            "by_subject": {
                s: {
                    "done": d["done"],
                    "todo": d["todo"],
                    "issues": d["issues"],
                }
                for s, d in by_subject.items()
            },
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_report(by_subject, total_done, total_todo)


if __name__ == "__main__":
    main()