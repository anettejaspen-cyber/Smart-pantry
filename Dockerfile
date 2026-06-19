version: '3.8'
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: meal_user
      POSTGRES_PASSWORD: meal_pass
      POSTGRES_DB: pantry_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://meal_user:meal_pass@db:5432/pantry_db
      - REDIS_URL=redis://redis:6379/0
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - DEMO_USER_ID=550e8400-e29b-41d4-a716-446655440000
    depends_on:
      - db
      - redis
    volumes:
      - ./backend:/app

  worker:
    build: ./worker
    environment:
      - DATABASE_URL=postgresql://meal_user:meal_pass@db:5432/pantry_db
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
    command: celery -A celery_worker worker --loglevel=info

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend

volumes:
  postgres_data:
