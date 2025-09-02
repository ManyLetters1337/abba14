# ABBA14 API

Простой API для работы с вопросами и ответами.  
Реализован на **Django + Django REST Framework**, использует **PostgreSQL** и запускается через **Docker Compose**.

---

## 📦 Функционал

### Вопросы (Questions)
- `GET /api/questions/` — список всех вопросов  
- `POST /api/questions/` — создать новый вопрос  
- `GET /api/questions/{id}/` — получить вопрос и все ответы на него  
- `DELETE /api/questions/{id}/` — удалить вопрос вместе с ответами  

### Ответы (Answers)
- `POST /api/questions/{id}/answers/` — добавить ответ к вопросу  
- `GET /api/answers/{id}/` — получить конкретный ответ  
- `DELETE /api/answers/{id}/` — удалить ответ  

### Логика
- Ответ нельзя создать к несуществующему вопросу  
- Один и тот же пользователь может оставлять несколько ответов  
- При удалении вопроса удаляются все ответы каскадно  

---

## ⚙️ Технические детали

- Python 3.10
- Django 4.x
- Django REST Framework
- PostgreSQL
- Docker & Docker Compose
- Логирование ошибок в файл `debug.log`  
- Тесты с использованием `pytest`

---

## 🚀 Запуск проекта

1. Склонировать репозиторий:
```bash
git clone https://github.com/ManyLetters1337/abba14.git
cd abba14
```
2. Создать файл .env (если требуется) с настройками БД и другими переменными среды.
3. Построить и запустить контейнеры Docker:
```bash
sudo docker compose up --build -d
```
4. Открыть API:
```bash
http://127.0.0.1:8001/
```
