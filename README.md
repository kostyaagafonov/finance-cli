# Finance CLI — трекер личных финансов

Автор: Агафонов Константин   
Группа: ИТ-4 
Репозиторий: https://github.com/kostyaagafonov/finance-cli

Консольная утилита для анализа личного бюджета. Обрабатывает доходы и
расходы, фильтрует транзакции по категориям, суммам и датам, рассчитывает
общий доход, расход, баланс, среднюю трату и расходы по категориям.

## Установка на macOS

Требуется Python 3.10 или новее. Из корня проекта:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Структура проекта

```text
finance-cli/
├── main.py
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── profile_project.py
├── update_report.py
├── data/
│   ├── input.json
│   ├── transactions.json
│   ├── transactions.csv
│   ├── output.json          # создаётся при запуске
│   └── app.log              # создаётся при запуске
├── examples/
│   └── demo_usage.sh
├── src/
│   └── financecli/
│       ├── __init__.py
│       ├── cli.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_analyzers.py
    ├── test_pipeline.py
    └── test_cli.py
```

## Входные данные

JSON содержит список словарей. Например:

```json
[
  {
    "amount": 50000.0,
    "category": "зарплата",
    "date": "2026-11-05",
    "type": "income"
  }
]
```

| Поле | Тип | Значение |
|---|---|---|
| amount | число | Неотрицательная конечная сумма в одной валюте |
| category | строка | Категория |
| date | строка | Дата YYYY-MM-DD |
| type | строка | income или expense |

CSV поддерживает те же поля. Первая строка содержит заголовки.

```csv
amount,category,date,type
50000,зарплата,2026-11-05,income
15000,аренда,2026-11-06,expense
```

## Запуск

```bash
python3 main.py --help
python3 main.py -i data/transactions.json -o data/output.json -m process --category продукты
python3 main.py -i data/transactions.json -o data/output.json -m analyze --min-amount 2000
python3 main.py -i data/transactions.json -o data/output.json -m stats --start 2026-11-01 --end 2026-11-30
python3 main.py -i data/input.json -o data/output.json -m process -v
python3 main.py -i data/transactions.csv -o data/output.json -m analyze
cat data/output.json
```

Сценарий демонстрации: `bash examples/demo_usage.sh`.

| Аргумент | Назначение |
|---|---|
| -i, --input | Входной JSON или CSV, обязательный |
| -o, --output | Выходной JSON, обязательный |
| -m, --mode | process, analyze или stats, обязательный |
| -v, --verbose | Подробный журнал DEBUG |
| --category | Категория |
| --min-amount | Минимальная сумма включительно |
| --start | Начальная дата включительно |
| --end | Конечная дата включительно |
| -h, --help | Справка |

Режим process сохраняет транзакции и итоги, analyze — все итоги,
stats — количество записей, среднюю трату и расходы по категориям.
Без фильтров демонстрационные данные дают доход 50 000, расход 24 700,
баланс 25 300, среднюю трату 6 175. Средняя трата при отсутствии
расходов равна нулю.

## Обработка ошибок и журнал

Код 0 — успех, 1 — ошибка чтения, 2 — ошибка записи,
3 — некорректный формат или данные. При некорректных аргументах
argparse также использует код 2.

Журнал записывается одновременно в консоль и data/app.log.
По умолчанию INFO, при -v доступен DEBUG. WARNING сообщает о пустой
выборке, ERROR — об ошибках. Файл открывается в режиме добавления.

## Тестирование

```bash
python3 -m unittest discover -s tests -v
python3 -m coverage run --source=src -m unittest discover -s tests -v
python3 -m coverage report -m
python3 -m coverage html
```

## Профилирование

```bash
python3 profile_project.py
```

Скрипт выполняет cProfile (топ-5 функций), timeit для двух фильтров,
сравнивает три режима и скорость расчёта до и после устранения
повторной валидации.

## Отчёт

В REPORT.md находятся все обязательные разделы. После заполнения
личных данных и создания Git-коммитов запустите
`python3 update_report.py` из активированного виртуального окружения.
Скрипт обновит результаты тестов, покрытия, профилирования, журнал
и историю Git текущего компьютера.

## Лицензия

MIT. Логи, выходные файлы, окружение, кэш и результаты coverage
исключены из Git через .gitignore.
