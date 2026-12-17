"""Заполнить отчёт фактическими результатами текущего компьютера."""
import platform
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(*args):
    """Выполнить команду и получить объединённый текст вывода."""
    result = subprocess.run(
        args, cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=True,
    )
    return result.stdout.strip()


def replace_section(report, name, content):
    """Заменить содержимое между служебными маркерами Markdown."""
    start = f'<!-- {name}:start -->'
    end = f'<!-- {name}:end -->'
    first = report.index(start) + len(start)
    last = report.index(end, first)
    return report[:first] + '\n' + content + '\n' + report[last:]


def fenced(content):
    """Оформить вывод команды блоком Markdown."""
    return '```text\n' + content + '\n```'


def main():
    """Внести проверенные результаты тестов и измерений."""
    print('Запуск тестов и сбор покрытия...')
    tests = run(
        sys.executable, '-m', 'coverage', 'run', '--source=src',
        '-m', 'unittest', 'discover', '-s', 'tests', '-v',
    )
    coverage = run(sys.executable, '-m', 'coverage', 'report', '-m')
    count = re.search(r'Ran (\d+) tests?', tests).group(1)
    percent = re.search(r'^TOTAL\s+\d+\s+\d+\s+(\d+%)', coverage,
                        re.MULTILINE).group(1)
    print(f'Тестов: {count}, покрытие: {percent}')
    print('Профилирование...')
    profile = run(sys.executable, 'profile_project.py')
    run(
        sys.executable, 'main.py', '-i', 'data/input.json',
        '-o', 'data/output.json', '-m', 'process', '-v',
        '--category', 'продукты',
    )
    logs = (ROOT / 'data/app.log').read_text(encoding='utf-8')
    try:
        history = run('git', 'log', '--graph', '--oneline', '--all')
        if not (ROOT / '.git').exists():
            history = 'История проекта ещё не создана.'
    except (OSError, subprocess.CalledProcessError):
        history = 'История проекта ещё не создана.'
    summary = (
        f'Среда измерений: {platform.platform()}, Python '
        f'{platform.python_version()}.\n\n'
        '| Показатель | Значение |\n'
        '|---|---:|\n'
        f'| Всего тестов | {count} |\n'
        f'| Пройдено | {count} |\n'
        '| Провалено | 0 |\n'
        f'| Покрытие кода | {percent} |'
    )
    report_path = ROOT / 'REPORT.md'
    report = report_path.read_text(encoding='utf-8')
    for name, content in {
        'summary': summary,
        'tests': fenced(tests),
        'coverage': fenced(coverage),
        'profile': fenced(profile),
        'logs': fenced('\n'.join(logs.splitlines()[-8:])),
        'history': fenced(history),
    }.items():
        report = replace_section(report, name, content)
    report_path.write_text(report, encoding='utf-8')
    print('REPORT.md обновлён.')


if __name__ == '__main__':
    main()
