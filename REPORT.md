# Итоговый проект: Finance CLI

> Разработка профессиональной консольной утилиты  
> Курс «Программирование на Python»

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | Finance CLI |
| Предметная область | Трекер личных финансов, вариант 2 |
| Автор | Агафонов Константин |
| Группа | ИТ-4 |
| Репозиторий | https://github.com/kostyaagafonov/finance-cli |
| Дата сдачи | 21.12.2026 |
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
Среда измерений: macOS-27.0.1-arm64-arm-64bit-Mach-O, Python 3.14.5.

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
Фильтр минимальной суммы влияет на расчет. ... [2026-12-17 19:10:42,382] [INFO] Запуск: analyze
[2026-12-17 19:10:42,383] [INFO] Результат сохранён: /var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmp6wucbdzc/output.json
ok
test_broken_json (test_cli.CLITests.test_broken_json)
Код 3 при нарушении синтаксиса JSON. ... [2026-12-17 19:10:42,384] [INFO] Запуск: process
[2026-12-17 19:10:42,384] [ERROR] Некорректные данные: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
ok
test_empty (test_cli.CLITests.test_empty)
Пустой JSON обрабатывается без деления на ноль. ... [2026-12-17 19:10:42,384] [INFO] Запуск: stats
[2026-12-17 19:10:42,384] [WARNING] Пустой список транзакций
[2026-12-17 19:10:42,384] [WARNING] Нет транзакций для результата
[2026-12-17 19:10:42,385] [INFO] Результат сохранён: /var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmp2f1skrtn/output.json
ok
test_help (test_cli.CLITests.test_help)
Точка входа выводит справку argparse. ... ok
test_invalid_minimum (test_cli.CLITests.test_invalid_minimum)
Минимальная сумма должна быть конечной и неотрицательной. ... [2026-12-17 19:10:42,435] [INFO] Запуск: process
[2026-12-17 19:10:42,435] [ERROR] Некорректные данные: Некорректный минимум суммы
ok
test_log_append (test_cli.CLITests.test_log_append)
Файл лога сохраняет предыдущие записи. ... [2026-12-17 19:10:42,436] [INFO] first
[2026-12-17 19:10:42,436] [DEBUG] second
ok
test_missing (test_cli.CLITests.test_missing)
Код 1 при отсутствии файла. ... [2026-12-17 19:10:42,436] [INFO] Запуск: process
[2026-12-17 19:10:42,436] [ERROR] Ошибка чтения: /var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmplsclt0a8/missing.json
ok
test_reverse_dates (test_cli.CLITests.test_reverse_dates)
Некорректный диапазон дат возвращает 3. ... [2026-12-17 19:10:42,437] [INFO] Запуск: process
[2026-12-17 19:10:42,437] [ERROR] Некорректные данные: Начало позже конца
ok
test_stats_csv (test_cli.CLITests.test_stats_csv)
CSV, даты и verbose работают из CLI. ... [2026-12-17 19:10:42,437] [INFO] Запуск: stats
[2026-12-17 19:10:42,437] [DEBUG] Вызов process
[2026-12-17 19:10:42,437] [DEBUG] Фильтр дат: осталось 2
[2026-12-17 19:10:42,437] [DEBUG] process: 0.000065 s
[2026-12-17 19:10:42,437] [INFO] Результат сохранён: /var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmpp72gvwvc/output.json
ok
test_success (test_cli.CLITests.test_success)
Успех возвращает 0 и создаёт корректный JSON. ... [2026-12-17 19:10:42,438] [INFO] Запуск: process
[2026-12-17 19:10:42,438] [INFO] Результат сохранён: /var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmpaandt7rf/output.json
ok
test_write_error (test_cli.CLITests.test_write_error)
Код 2 при попытке записать в каталог. ... [2026-12-17 19:10:42,439] [INFO] Запуск: process
[2026-12-17 19:10:42,439] [ERROR] Ошибка сохранения: [Errno 21] Is a directory: '/var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmp5b6uffsh'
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
Ran 35 tests in 0.060s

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
         14067 function calls in 0.004 seconds

   Ordered by: internal time
   List reduced from 43 to 5 due to restriction <5>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.003    0.003    0.003    0.003 analyzer.py:78(summarize_rows)
     5001    0.001    0.000    0.001    0.000 analyzer.py:67(<genexpr>)
     5000    0.000    0.000    0.000    0.000 {method 'copy' of 'dict' objects}
        1    0.000    0.000    0.004    0.004 processor.py:22(process)
     4000    0.000    0.000    0.000    0.000 {method 'get' of 'dict' objects}


=== timeit: 1000 вызовов каждого фильтра ===
category_filter: 0.100891 с, 0.100891 мс/вызов
amount_filter: 0.170347 с, 0.170347 мс/вызов

=== Сравнение режимов (ядро, среднее из 10) ===
process: 0.002209 с
analyze: 0.002248 с
stats: 0.002212 с

=== Оптимизация: устранение повторной валидации ===
До: 0.005994 с
После: 0.001905 с
Отношение времени до/после: 3.15x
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
[2026-12-17 19:10:42,438] [INFO] Результат сохранён: /var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmpaandt7rf/output.json
[2026-12-17 19:10:42,439] [INFO] Запуск: process
[2026-12-17 19:10:42,439] [ERROR] Ошибка сохранения: [Errno 21] Is a directory: '/var/folders/jq/4fdmz46j3035_lsj0h8xsw6m0000gn/T/tmp5b6uffsh'
[2026-12-17 19:10:43,488] [INFO] Запуск: process
[2026-12-17 19:10:43,489] [DEBUG] Вызов process
[2026-12-17 19:10:43,489] [DEBUG] Фильтр категории: осталось 1
[2026-12-17 19:10:43,489] [DEBUG] process: 0.000061 s
[2026-12-17 19:10:43,489] [INFO] Результат сохранён: data/output.json
```
<!-- logs:end -->

## Приложение В. История коммитов

<!-- history:start -->
```text
* 7d947f0 docs: add report and profiling
*   a808e00 merge: integrate command line interface
|\  
| * 624c106 test: add finance unit tests
| * 86cb6a9 feat: add command line interface and logging
|/  
*   aacbbbb merge: integrate finance core
|\  
| * e67e24b feat: add decorators and processing pipeline
| * a8c2520 feat: implement finance tracker and filters
|/  
* edbc200 chore: initialize finance project
```
<!-- history:end -->

Отчёт подготовлен в рамках итогового проекта курса
«Программирование на Python».
