# Индивидуальное задание по учебной практике

В репозитории собраны решения пяти кейс-задач по технологической (проектно-технологической) практике.

## Состав работы

1. [Дата рождения и электронное табло](case_1_birthday) — консольная программа на Python.
2. [Счётчик](case_2_counter) — HTML, CSS и JavaScript без библиотек.
3. [Персональное приветствие](case_3_django) — веб-приложение на Django с базой SQLite.
4. [Калькулятор](case_4_calculator) — четыре математические операции на JavaScript.
5. [Аналитический обзор](case_5_analysis.md) — разбор Django-приложения по критериям задания.

Исходная формулировка находится в файле [1_individualnoe_zadanie.pdf](1_individualnoe_zadanie.pdf).

## Запуск кейса № 1

Требуется Python 3.10 или новее.

```shell
cd case_1_birthday
python birthday.py
```

Тесты (нужен пакет `pytest`):

```shell
pip install pytest
python -m pytest
```

## Запуск кейсов № 2 и № 4

Откройте `index.html` из соответствующей папки в любом современном браузере. Дополнительные зависимости не требуются.

## Запуск кейса № 3

```shell
cd case_3_django
python -m venv .venv
```

Windows:

```shell
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

После запуска приложение доступно по адресу `http://127.0.0.1:8000/`.

Проверка:

```shell
python manage.py check
python manage.py test
```
