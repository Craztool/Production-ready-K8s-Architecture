# pyrefly: ignore [missing-import]
import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    try:
        # Вот тут происходит магия DevOps!
        # Python читает переменные, которые Кубернетис впрыснул в контейнер из Секрета
        conn = psycopg2.connect(
            host="postgres-svc", # <-- Обращаемся к БД по DNS-имени нашего Headless Service!
            database=os.environ.get("POSTGRES_DB", "postgres"),
            user=os.environ.get("POSTGRES_USER", "postgres"),
            password=os.environ.get("POSTGRES_PASSWORD", "postgres")
        )
        return conn
    except Exception as e:
        print(f"Ошибка подключения к БД: {e}")
        return None

@app.route('/api/status')
def status():
    conn = get_db_connection()
    if conn:
        conn.close()
        return jsonify({"status": "success", "message": "Бэкенд успешно подключился к базе данных!"}), 200
    else:
        return jsonify({"status": "error", "message": "Нет связи с БД"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
