# Итоговый проект: Finance CLI

> Разработка профессиональной консольной утилиты  
> Курс «Программирование на Python»

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | Finance CLI |
| Предметная область | Трекер личных финансов, вариант 2 |
| Автор | [Фамилия Имя] |
| Группа | [номер группы] |
| Репозиторий | [ссылка на GitHub] |
| Дата сдачи | [дата] |
| Версия | 1.0.0 |

## 2. Описание предметной области

### 2.1. Что делает проект

Finance CLI — консольная утилита для учёта личного бюджета.
Она загружает транзакции, позволяет отобрать записи по категориям, датам
и суммам, рассчитывает доходы, расходы, баланс и среднюю трату.
Результаты записываются в JSON, что позволяет использовать их дальше.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| amount | число | Неотрицательная сумма |
| category | строка | Категория транзакции |
| date | строка | Дата YYYY-MM-DD |
| type | строка | income или expense |

Основной формат JSON позволяет хранить список структурированных записей
с разнотипными полями. CSV поддерживает табличные данные.

### 2.3. Пример входного файла

```json
[
  {"amount": 50000, "category": "зарплата", "date": "2026-11-05", "type": "income"},
  {"amount": 15000, "category": "аренда", "date": "2026-11-06", "type": "expense"}
]
```

## 3. Архитектура проекта

### 3.1. Структура каталогов

```text
finance-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── profile_project.py
├── update_report.py
├── data/
│   ├── input.json
│   ├── transactions.json
│   └── transactions.csv
├── src/financecli/
│   ├── __init__.py
│   ├── cli.py
│   ├── logger.py
│   ├── factories/
│   │   ├── __init__.py
│   │   └── transformers.py
│   ├── decorators/
│   │   ├── __init__.py
│   │   └── tools.py
│   ├── analyzers/
│   │   ├── __init__.py
│   │   └── analyzer.py
│   └── pipeline/
│       ├── __init__.py
│       └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_cli.py
└── examples/
    └── demo_usage.sh
```

```mermaid
flowchart TD
    A["main.py и CLI"] --> B["FinanceTracker: JSON / CSV"]
    B --> C["Pipeline: фабрики фильтров"]
    C --> D["Подсчёт финансовых показателей"]
    D --> E["Запись результата в JSON"]
    A --> F["Журнал консоли и файла"]
    C --> F
```

### 3.2. Модули

| Модуль | Назначение | Лабораторная работа |
|---|---|---|
| factories | Замыкания для фильтрации | ЛР 8 |
| decorators | Логирование, подсчёт вызовов и время | ЛР 8 |
| analyzers | FinanceTracker, магические методы, класс-методы | ЛР 7, 9 |
| pipeline | Конвейер обработки | ЛР 8 |
| cli.py, main.py | argparse, pathlib, коды завершения | ЛР 10 |
| logger.py | logging с выводом в консоль и файл | ЛР 11 |
| profile_project.py | cProfile и timeit | ЛР 11 |
| tests | Юнит-тестирование и coverage | ЛР 12 |

### 3.3. Реализованные компоненты

- create_category_filter(category) — отбор по категории.
- create_amount_filter(min_amount) — отбор по минимальной сумме.
- create_date_range_filter(start, end) — отбор по диапазону дат.
- create_pipeline(filters) — последовательное применение замыканий.
- @log_calls — регистрация вызова.
- @count_calls — хранение счётчика вызовов.
- @measure_time — измерение длительности вызова через perf_counter.
- FinanceTracker.from_json(path) и FinanceTracker.from_csv(path)
  — альтернативные конструкторы с @classmethod и cls(...).
- __len__ — количество транзакций; __str__ — описание; __call__ —
  расчёт итогов; __iter__ — выдача копий транзакций.
- Инкапсуляция обеспечена хранением списка в _rows и выдачей копий.
- Pipeline.process() применяет фильтры и формирует результат режима.

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|---|---|---|
| --input | -i | Path | Входной JSON/CSV |
| --output | -o | Path | Выходной JSON |
| --mode | -m | str | process/analyze/stats |
| --verbose | -v | флаг | Уровень DEBUG |
| --category | — | str | Категория |
| --min-amount | — | float | Нижняя граница суммы |
| --start | — | date | Начальная дата |
| --end | — | date | Конечная дата |
| --help | -h | флаг | Справка |

Коды завершения 0/1/2/3 означают успех, ошибку чтения, ошибку записи
и некорректные данные соответственно.

## 4. Результаты тестирования

### 4.1. Сводка и среда

<!-- summary:start -->
Среда измерений: Linux-6.18.64-x86_64-with-glibc2.41, Python 3.12.16.

| Показатель | Значение |
|---|---:|
| Всего тестов | 35 |
| Пройдено | 35 |
| Провалено | 0 |
| Покрытие кода | 95% |
<!-- summary:end -->

### 4.2. Вывод unittest

<!-- tests:start -->
```text
test_categories (test_analyzers.AnalyzerTests.test_categories)
Расходы группируются по категориям. ... ok
test_csv (test_analyzers.AnalyzerTests.test_csv)
CSV и JSON дают одинаковые итоги. ... ok
test_empty (test_analyzers.AnalyzerTests.test_empty)
При пустом вводе деления на ноль нет. ... ok
test_invalid_transaction (test_analyzers.AnalyzerTests.test_invalid_transaction)
Неполная транзакция отклоняется. ... ok
test_invalid_type (test_analyzers.AnalyzerTests.test_invalid_type)
Неизвестный тип транзакции отклоняется. ... ok
test_json (test_analyzers.AnalyzerTests.test_json)
JSON загружается в объект класса. ... ok
test_magic (test_analyzers.AnalyzerTests.test_magic)
Проверить len, str, call, iter и выдачу копий. ... ok
test_missing (test_analyzers.AnalyzerTests.test_missing)
Отсутствующий входной файл вызывает FileNotFoundError. ... ok
test_negative_amount (test_analyzers.AnalyzerTests.test_negative_amount)
Отрицательная сумма отклоняется. ... ok
test_only_income (test_analyzers.AnalyzerTests.test_only_income)
Средняя трата равна нулю при отсутствии расходов. ... ok
test_totals (test_analyzers.AnalyzerTests.test_totals)
Суммы и баланс совпадают с ручным расчётом. ... ok
test_analyze (test_cli.CLITests.test_analyze)
Фильтр минимальной суммы влияет на расчет. ... [2026-12-17 18:37:59,351] [INFO] Запуск: analyze
[2026-12-17 18:37:59,352] [INFO] Результат сохранён: /workspace/scratch/b76b87a1792d/build/finance-cli/tmphzzscczk/output.json
ok
test_broken_json (test_cli.CLITests.test_broken_json)
Код 3 при нарушении синтаксиса JSON. ... [2026-12-17 18:37:59,356] [INFO] Запуск: process
[2026-12-17 18:37:59,356] [ERROR] Некорректные данные: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
ok
test_empty (test_cli.CLITests.test_empty)
Пустой JSON обрабатывается без деления на ноль. ... [2026-12-17 18:37:59,357] [INFO] Запуск: stats
[2026-12-17 18:37:59,357] [WARNING] Пустой список транзакций
[2026-12-17 18:37:59,358] [WARNING] Нет транзакций для результата
[2026-12-17 18:37:59,358] [INFO] Результат сохранён: /workspace/scratch/b76b87a1792d/build/finance-cli/tmptbxpuj70/output.json
ok
test_help (test_cli.CLITests.test_help)
Точка входа выводит справку argparse. ... ok
test_invalid_minimum (test_cli.CLITests.test_invalid_minimum)
Минимальная сумма должна быть конечной и неотрицательной. ... [2026-12-17 18:37:59,423] [INFO] Запуск: process
[2026-12-17 18:37:59,423] [ERROR] Некорректные данные: Некорректный минимум суммы
ok
test_log_append (test_cli.CLITests.test_log_append)
Файл лога сохраняет предыдущие записи. ... [2026-12-17 18:37:59,423] [INFO] first
[2026-12-17 18:37:59,424] [DEBUG] second
ok
test_missing (test_cli.CLITests.test_missing)
Код 1 при отсутствии файла. ... [2026-12-17 18:37:59,425] [INFO] Запуск: process
[2026-12-17 18:37:59,425] [ERROR] Ошибка чтения: /workspace/scratch/b76b87a1792d/build/finance-cli/tmpoxakw2io/missing.json
ok
test_reverse_dates (test_cli.CLITests.test_reverse_dates)
Некорректный диапазон дат возвращает 3. ... [2026-12-17 18:37:59,427] [INFO] Запуск: process
[2026-12-17 18:37:59,427] [ERROR] Некорректные данные: Начало позже конца
ok
test_stats_csv (test_cli.CLITests.test_stats_csv)
CSV, даты и verbose работают из CLI. ... [2026-12-17 18:37:59,428] [INFO] Запуск: stats
[2026-12-17 18:37:59,429] [DEBUG] Вызов process
[2026-12-17 18:37:59,429] [DEBUG] Фильтр дат: осталось 2
[2026-12-17 18:37:59,429] [DEBUG] process: 0.000129 s
[2026-12-17 18:37:59,429] [INFO] Результат сохранён: /workspace/scratch/b76b87a1792d/build/finance-cli/tmpjtfl6u7k/output.json
ok
test_success (test_cli.CLITests.test_success)
Успех возвращает 0 и создаёт корректный JSON. ... [2026-12-17 18:37:59,431] [INFO] Запуск: process
[2026-12-17 18:37:59,431] [INFO] Результат сохранён: /workspace/scratch/b76b87a1792d/build/finance-cli/tmpj6mpfn14/output.json
ok
test_write_error (test_cli.CLITests.test_write_error)
Код 2 при попытке записать в каталог. ... [2026-12-17 18:37:59,432] [INFO] Запуск: process
[2026-12-17 18:37:59,432] [ERROR] Ошибка сохранения: [Errno 21] Is a directory: '/workspace/scratch/b76b87a1792d/build/finance-cli/tmpeochzsc8'
ok
test_amount_boundary (test_factories.FactoryTests.test_amount_boundary)
Минимальная сумма включается в выборку. ... ok
test_category (test_factories.FactoryTests.test_category)
Категория выбирает одну подходящую запись. ... ok
test_combined (test_factories.FactoryTests.test_combined)
Фильтры применяются последовательно. ... ok
test_date_boundaries (test_factories.FactoryTests.test_date_boundaries)
Обе границы диапазона включаются. ... ok
test_empty (test_factories.FactoryTests.test_empty)
Пустой список не вызывает ошибок. ... ok
test_independent_closures (test_factories.FactoryTests.test_independent_closures)
Разные фабрики сохраняют собственные параметры. ... ok
test_no_match (test_factories.FactoryTests.test_no_match)
Несуществующая категория даёт пустой результат. ... ok
test_analyze (test_pipeline.PipelineTests.test_analyze)
Режим analyze возвращает финансовые итоги. ... ok
test_decorators (test_pipeline.PipelineTests.test_decorators)
Декораторы сохраняют имя и считают вызовы. ... ok
test_invalid_mode (test_pipeline.PipelineTests.test_invalid_mode)
Неверный режим отклоняется. ... ok
test_iteration (test_pipeline.PipelineTests.test_iteration)
Конвейер доступен для итерации. ... ok
test_process (test_pipeline.PipelineTests.test_process)
Режим process включает отфильтрованные записи и итоги. ... ok
test_stats (test_pipeline.PipelineTests.test_stats)
Режим stats возвращает статистику расходов. ... ok

----------------------------------------------------------------------
Ran 35 tests in 0.090s

OK
```
<!-- tests:end -->

### 4.3. Coverage

<!-- coverage:start -->
```text
Name                                       Stmts   Miss  Cover   Missing
------------------------------------------------------------------------
src/financecli/__init__.py                     4      0   100%
src/financecli/analyzers/__init__.py           2      0   100%
src/financecli/analyzers/analyzer.py          64      4    94%   16, 25, 28, 54
src/financecli/cli.py                         73      8    89%   46-49, 61, 99-101
src/financecli/decorators/__init__.py          2      0   100%
src/financecli/decorators/tools.py            25      0   100%
src/financecli/factories/__init__.py           2      0   100%
src/financecli/factories/transformers.py      26      0   100%
src/financecli/logger.py                       7      0   100%
src/financecli/pipeline/__init__.py            2      0   100%
src/financecli/pipeline/processor.py          23      0   100%
------------------------------------------------------------------------
TOTAL                                        230     12    95%
```
<!-- coverage:end -->

### 4.4. Что покрывают тесты

| Модуль | Число тестов | Проверки |
|---|---:|---|
| Фабрики | 7 | Категории, суммы, даты, границы, независимость замыканий |
| Анализатор | 11 | JSON, CSV, итоги, магические методы, пустой ввод |
| Конвейер и декораторы | 6 | Три режима, итерация, неверный режим, счётчик |
| CLI и журнал | 11 | Коды 0–3, фильтры, помощь, добавление лога |

## 5. Результаты профилирования

### 5.1–5.3. cProfile, timeit и сравнение режимов

Команда запуска: `python3 profile_project.py`.

Используется один набор из 5000 транзакций. cProfile выводит 5 функций
по собственному времени. timeit измеряет два фильтра по 1000 вызовов
и среднее время ядра трёх режимов за 10 запусков.
При сравнении оптимизации измеряется лучшее из трёх серий по 20 вызовов.

<!-- profile:start -->
```text
Набор данных: 5000 транзакций

=== cProfile: топ-5 по собственному времени ===
         14077 function calls in 0.009 seconds

   Ordered by: internal time
   List reduced from 45 to 5 due to restriction <5>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     5000    0.004    0.000    0.004    0.000 {method 'copy' of 'dict' objects}
        1    0.003    0.003    0.004    0.004 analyzer.py:78(summarize_rows)
     5001    0.001    0.000    0.004    0.000 analyzer.py:67(<genexpr>)
     4000    0.000    0.000    0.000    0.000 {method 'get' of 'dict' objects}
        1    0.000    0.000    0.009    0.009 processor.py:22(process)


=== timeit: 1000 вызовов каждого фильтра ===
category_filter: 0.142435 с, 0.142435 мс/вызов
amount_filter: 0.185701 с, 0.185701 мс/вызов

=== Сравнение режимов (ядро, среднее из 10) ===
process: 0.002991 с
analyze: 0.002952 с
stats: 0.002494 с

=== Оптимизация: устранение повторной валидации ===
До: 0.007876 с
После: 0.002187 с
Отношение времени до/после: 3.60x
Итоги обеих реализаций совпадают.
```
<!-- profile:end -->

### 5.4. Узкое место и рекомендация по оптимизации

В конвейере можно выделить операции обхода данных, копирования и
преобразования чисел. В прежнем подходе для расчёта результатов
создавался новый FinanceTracker из уже проверенных записей и
повторно проверял каждую из них. В текущей реализации
summarize_rows принимает отфильтрованные проверенные записи и
вычисляет показатели за один проход. Скрипт проверяет совпадение
результатов обоих подходов и измеряет затраченное время.

Рекомендация на будущее — индексировать данные по категориям при
большом числе повторяющихся запросов.

## 6. Выводы

### 6.1. Что удалось

- Реализовать три режима CLI и загрузку двух форматов.
- Создать три фильтра-замыкания, конвейерную фабрику и три декоратора.
- Рассчитать финансовые показатели, обработать ошибки и добавить журнал.
- Подготовить тесты, измерение покрытия и профилирование.

### 6.2. Ограничения

Поддерживается одна валюта. Утилита рассчитана на анализ входного файла,
интерактивное добавление транзакций не реализовано. Выходные суммы
представлены в JSON как числа с плавающей точкой.

### 6.3. Возможные улучшения

Добавить импорт банковских выписок, работу с несколькими валютами и
ротацию журнала.

## Приложение А. Примеры запуска

```bash
python3 main.py -i data/transactions.json -o data/output.json -m process --category продукты
python3 main.py -i data/transactions.json -o data/output.json -m analyze --min-amount 2000
python3 main.py -i data/transactions.json -o data/output.json -m stats --start 2026-11-01 --end 2026-11-30
python3 main.py -i data/input.json -o data/output.json -m process -v
python3 main.py -i data/transactions.csv -o data/output.json -m analyze
```

## Приложение Б. Пример журнала

<!-- logs:start -->
```text
[2026-12-17 18:37:59,431] [INFO] Результат сохранён: /workspace/scratch/b76b87a1792d/build/finance-cli/tmpj6mpfn14/output.json
[2026-12-17 18:37:59,432] [INFO] Запуск: process
[2026-12-17 18:37:59,432] [ERROR] Ошибка сохранения: [Errno 21] Is a directory: '/workspace/scratch/b76b87a1792d/build/finance-cli/tmpeochzsc8'
[2026-12-17 18:38:00,828] [INFO] Запуск: process
[2026-12-17 18:38:00,828] [DEBUG] Вызов process
[2026-12-17 18:38:00,828] [DEBUG] Фильтр категории: осталось 1
[2026-12-17 18:38:00,828] [DEBUG] process: 0.000080 s
[2026-12-17 18:38:00,829] [INFO] Результат сохранён: data/output.json
```
<!-- logs:end -->

## Приложение В. История коммитов

<!-- history:start -->
```text
История проекта ещё не создана.
```
<!-- history:end -->

Отчёт подготовлен в рамках итогового проекта курса
«Программирование на Python».
