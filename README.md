Этот проект — простой трекер привычек на FastAPI с хранением данных в SQLite.

Описание
Сервис позволяет создавать привычки (daily/weekly), отмечать их выполнение по датам и получать статистику: текущий streak, общее число выполнений, первую и последнюю дату. Логика подсчёта streak вынесена в отдельный модуль, что упрощает тестирование и дальнейшее развитие.

Технологии
Python 3.10+

FastAPI

SQLAlchemy + SQLite

Pydantic

Pytest

Установка и запуск
bash
git clone <repo-url> habit_tracker
cd habit_tracker

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
Приложение будет доступно по адресу: http://127.0.0.1:8000.

Документация Swagger: http://127.0.0.1:8000/docs.

Основные эндпоинты
GET /health — проверка состояния сервера.

POST /habits — создать привычку (name, description?, period: "daily"|"weekly").

GET /habits — список всех привычек.

GET /habits/{habit_id} — получить привычку по id.

POST /habits/{habit_id}/checkins — добавить check-in (по умолчанию сегодняшняя дата или done_date).

GET /habits/{habit_id}/stats — статистика по привычке (streak, total, first/last date).

Тесты
Для запуска unit‑тестов streak‑логики:

bash
pytest -q