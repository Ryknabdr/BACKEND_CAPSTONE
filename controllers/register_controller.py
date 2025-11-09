from flask import Blueprint, request, jsonify
import bcrypt
import pymysql

register_bp = Blueprint('register_bp', __name__)

# Fungsi buat koneksi ke database MySQL
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='makanan_rekomendasi',  # ganti sesuai nama DB kamu
        cursorclass=pymysql.cursors.DictCursor
    )

@register_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    # Validasi input
    if not data or not all(k in data for k in ('username', 'password', 'email')):
        return jsonify({'message': 'Missing fields'}), 400

    username = data['username']
    password = data['password']
    email = data['email']
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    conn = get_connection()
    cur = conn.cursor()

    # Cek apakah username sudah ada
    cur.execute("SELECT * FROM users WHERE username = %s", (username,))
    existing_user = cur.fetchone()
    if existing_user:
        cur.close()
        conn.close()
        return jsonify({'message': 'Username already exists'}), 409

    # Simpan user baru
    cur.execute(
        "INSERT INTO users (username, password, email) VALUES (%s, %s, %s)",
        (username, hashed_password.decode('utf-8'), email)
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'User registered successfully'}), 201
