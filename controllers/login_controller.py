from flask import Blueprint, request, jsonify
import mysql.connector
import bcrypt

login_bp = Blueprint('login_bp', __name__)

# 🔹 Fungsi koneksi database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="makanan_rekomendasi"
    )

@login_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'status': 'error', 'message': 'Email dan password wajib diisi'}), 400

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # 🔹 Ambil user berdasarkan email saja
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if not user:
        return jsonify({'status': 'error', 'message': 'Email tidak ditemukan'}), 401

    # 🔹 Verifikasi password hash dengan bcrypt
    if bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
        return jsonify({
            'status': 'success',
            'message': 'Login berhasil',
            'data': {
                'id': user['id'],
                'username': user['username'],
                'email': user['email']
            }
        }), 200
    else:
        return jsonify({'status': 'error', 'message': 'Email atau password salah'}), 401
