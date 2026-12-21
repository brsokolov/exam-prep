# Подготовка к экзаменам 2026–2027

![Daily Task Check](https://github.com/brsokolov/exam-prep/actions/workflows/daily-check.yml/badge.svg)
![Progress Check](https://github.com/brsokolov/exam-prep/actions/workflows/progress.yml/badge.svg)
![Issues](https://img.shields.io/github/issues/brsokolov/exam-prep)
![Last commit](https://img.shields.io/github/last-commit/brsokolov/exam-prep)

Репозиторий для системной подготовки по русскому языку и информатике.

## Цели
- Русский язык: 45+ первичных баллов
- Информатика: 25+ первичных баллов

## Текущие результаты
| Предмет | Первичный балл | Дата |
|---|---|---|
| Русский язык | 36 | 08.12.2026 |
| Информатика | 18 | 12.12.2026 |

## Быстрый старт

1. Клонируй репозиторий:

```bash
git clone https://github.com/brsokolov/exam-prep.git
cd exam-prep
```

2. Проверь прогресс локально (требуется `gh auth login`):

```bash
python scripts/check_progress.py
```

3. Открой [Issues](https://github.com/brsokolov/exam-prep/issues) — статус задач ведётся там.
4. Разбор ошибок фиксируй в `templates/error-log.md`.

## Как считается статус

- **Задачи:** `open` / `closed` в GitHub Issues — это источник истины для прогресса.
- **Дни интенсива:** колонка «Статус» в таблице расписания ниже (`[x]`).
- **CI:** `.github/workflows/progress.yml` запускает `scripts/check_progress.py` по расписанию и при изменении Issues.
- **Локально:** `python scripts/check_progress.py` (читает Issues через `gh`).

## Расписание интенсива (1–8 января)

| Дата | День | Русский язык | Информатика | Дополнительно | Issue | Статус |
|---|---|---|---|---|---|---|
| 01.01 | Пт | Отдых | Отдых | Восстановление, сон, прогулки | — | [x] |
| 02.01 | Сб | Задания 11, 14, 16, 23, 24, 26 | Задания 5, 6, 15 | Лист ошибок | [RUS-03](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-03%5D), [RUS-04](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-04%5D), [RUS-05](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-05%5D), [RUS-07](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-07%5D), [RUS-08](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-08%5D), [RUS-09](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-09%5D), [INF-01](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-01%5D), [INF-02](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-02%5D), [INF-03](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-03%5D) | [ ] |
| 03.01 | Вс | Задания 2, 21, 23, 24 | Задания 25–27 (Python) | 2–3 задачи по коду | [RUS-01](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-01%5D), [RUS-06](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-06%5D), [RUS-07](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-07%5D), [RUS-08](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-08%5D), [INF-06](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-06%5D) | [ ] |
| 04.01 | Пн | Повторение слабых тем | Задания 5, 6, 15 | Облегчённый день | [RUS-03](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-03%5D), [RUS-04](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-04%5D), [INF-01](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-01%5D), [INF-02](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-02%5D), [INF-03](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-03%5D) | [ ] |
| 05.01 | Вт | Сочинение, критерий К4 | Задания 15, 21, 22 | Проверка по К1–К10 | [RUS-09](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-09%5D), [RUS-10](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-10%5D), [INF-03](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-03%5D), [INF-04](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-04%5D), [INF-05](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-05%5D) | [ ] |
| 06.01 | Ср | Мини-тест по слабым номерам | Задания 24–27 | Разбор ошибок | [RUS-01](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-01%5D), [RUS-02](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-02%5D), [RUS-06](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BRUS-06%5D), [INF-06](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+%5BINF-06%5D) | [ ] |
| 07.01 | Чт | Повторение листа ошибок | Повторение листа ошибок | Облегчённый день (Рождество) | — | [ ] |
| 08.01 | Пт | Итоговая диагностика (15 заданий) | Итоговая диагностика (8–10 задач) | План на январь | [Все открытые](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+is%3Aopen) | [ ] |

> **Режим дня:** 2–2,5 часа в день. Утро — теория, день — практика, вечер — отдых.  
> **Правило:** каждый день заполняй `templates/error-log.md` и отмечай статус дня в таблице.

## Issues и Milestones
- [Все issues](https://github.com/brsokolov/exam-prep/issues)
- [Открытые задачи](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+is%3Aopen)
- [Закрытые задачи](https://github.com/brsokolov/exam-prep/issues?q=is%3Aissue+is%3Aclosed)
- [Milestones](https://github.com/brsokolov/exam-prep/milestones)

## Структура

```text
exam-prep/
├── .github/workflows/   # daily-check.yml, progress.yml
├── docs/                # plan.md, winter-intensive.md, results.md
├── tasks/               # исходные списки задач по предметам
│   ├── math/
│   ├── russian/
│   └── informatics/
├── templates/           # error-log.md, daily-checklist.md
├── scripts/             # check_progress.py (прогресс по Issues)
├── tasks.md             # OpenSpec-бэклог (источник для Issues)
├── .gitattributes
├── LICENSE
└── README.md
```

## Как работать

1. **Статус задач живёт в GitHub Issues.** Открытая задача — `open`, выполненная — `closed`. При изменении issues прогресс пересчитывается workflow.
2. **Ежедневно** отмечай выполненный день в таблице расписания (`[x]` в колонке «Статус») и фиксируй разбор в `templates/error-log.md`.
3. **Ошибки и повторения** веди в `templates/error-log.md`.
4. **Раз в неделю** обновляй `docs/results.md` (фактические баллы пробников).
5. **`tasks.md`** — исходный реестр задач (OpenSpec-бэклог). Нужен для создания/восстановления Issues, а не для отслеживания статуса.
6. **Проверка прогресса локально:** `python scripts/check_progress.py`. В CI то же самое делает `.github/workflows/progress.yml`.
