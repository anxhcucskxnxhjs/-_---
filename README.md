# Анализ длительности операций
Учебная выборка содержит время трёх операций в минутах.
Стек: Python, Pandas, JupyterLab.
## Запуск из корня проекта
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
jupyter lab notebooks/analysis.ipynb
## Каталоги
notebooks/ — исследование; src/ — расчёт; tests/ — проверки.
data/raw/ — исходные данные; data/processed/ — результаты.
models/ — модели; docs/ — документация.
