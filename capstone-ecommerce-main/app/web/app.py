from flask import Flask, jsonify, request
import boto3
import redis
import pymysql
import os
import json

app = Flask(__name__)

# Database Connection (RDS MySQL)
def get_db_connection():
    connection = pymysql.connect(
        host=os.environ.get('DB_HOST'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME'),
        cursorclass=pymysql.cursors.DictCursor
    )
    return connection


# Cache Connection (ElastiCache Redis)
def get_cache_connection():
    cache = redis.Redis(
        host=os.environ.get('REDIS_HOST'),   # Fixed
        port=6379,
        decode_responses=True
    )
    return cache


# SQS Connection
def get_sqs_client():
    return boto3.client(
        'sqs',
        region_name=os.environ.get('AWS_REGION', 'us-east-1')
    )


# ==========================
# Routes
# ==========================

# Home Route (ALB Health Check)
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "Capstone E-commerce API is running"
    }), 200


# Application Health Check
@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy'
    }), 200


# Get Products
@app.route('/products', methods=['GET'])
def get_products():
    cache = get_cache_connection()
    cache_key = "products"

    # Check Redis cache first
    cached = cache.get(cache_key)

    if cached:
        return jsonify({
            "source": "cache",
            "products": json.loads(cached)
        }), 200

    # Cache miss - query RDS
    connection = get_db_connection()

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()

    connection.close()

    # Store in Redis for 60 seconds
    cache.setex(cache_key, 60, json.dumps(products))

    return jsonify({
        "source": "database",
        "products": products
    }), 200


# Place Order
@app.route('/orders', methods=['POST'])
def place_order():

    order = request.get_json()

    sqs = get_sqs_client()
    queue_url = os.environ.get('SQS_QUEUE_URL')

    sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=json.dumps(order)
    )

    return jsonify({
        "message": "Order placed successfully",
        "order": order
    }), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)