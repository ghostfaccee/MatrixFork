# Работа с матрицей

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#)
[![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)](#)
[![Windows](https://custom-icon-badges.demolab.com/badge/Windows-0078D6?logo=windows11&logoColor=white)](#)

Консольная программа для создания и обработки матриц с помощью NumPy.

## Установка и запуск

Установите Python 3.14 и зависимости проекта:

**Linux:**
```bash
python3 -m venv .venv # создание виртуального окружения
source .venv/bin/activate # активация виртуального окружения
pip install -r requirements.txt # установка зависимостей
python3 main.py # запуск проекта
```

**Windows:**
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

*Примечание: если в Windows команда python не найдена используйте `py`*

### pep8
Проверка проекта на стандарт pep8

**Linux**
```bash
source .venv/bin/activate
flake8 --config=flake8.ini
```

**Windows:**
```
.venv\Scripts\activate
flake8 --config=flake8.ini
```
