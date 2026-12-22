
from flask import Flask, jsonify, request
import psycopg2
import redis
import os
import json

app = Flask(__name__)


def get_db():
    return psycopg2.connect(
        host=os.getenv('DB_HOST', 'db'),
        database=os.getenv('DB_NAME', 'blog'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'secret')
    )


def get_cache():
    return redis.Redis(
        host=os.getenv('REDIS_HOST', 'cache'),
        port=6379,
        decode_responses=True
    )


@app.route('/api/posts', methods=['GET'])
def get_posts():
    r = get_cache()
    cached = r.get('posts')

    if cached:
        return jsonify({"source": "cache", "posts": json.loads(cached)})

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        'SELECT id, title, content, created_at::text FROM posts ORDER BY created_at DESC'
    )

    posts = [
        {
            "id": row[0],
            "title": row[1],
            "content": row[2],
            "created_at": row[3]
        }
        for row in cur.fetchall()
    ]

    cur.close()
    conn.close()

    r.setex('posts', 60, json.dumps(posts))

    return jsonify({"source": "database", "posts": posts})


@app.route('/api/posts', methods=['POST'])
def create_post():
    data = request.get_json()

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        'INSERT INTO posts (title, content) VALUES (%s, %s) RETURNING id',
        (data['title'], data['content'])
    )

    post_id = cur.fetchone()[0]
    conn.commit()

    cur.close()
    conn.close()

    get_cache().delete('posts')

    return jsonify({"id": post_id, "message": "Post created"}), 201


# Nowa funkcjonalność - wyszukiwanie postów po tytule
@app.route('/api/posts/search', methods=['GET'])
def search_posts():
    query = request.args.get('q', '')

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        'SELECT id, title, content FROM posts WHERE title ILIKE %s',
        ('%' + query + '%',)
    )

    posts = [
        {
            "id": row[0],
            "title": row[1],
            "content": row[2]
        }
        for row in cur.fetchall()
    ]

    cur.close()
    conn.close()

    return jsonify({"posts": posts})


# Endpoint sprawdzający stan aplikacji
@app.route('/health')
def health():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
