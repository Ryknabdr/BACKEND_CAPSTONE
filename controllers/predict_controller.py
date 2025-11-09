from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import os
import pandas as pd

predict_bp = Blueprint('predict', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
DATASET_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'manual.xlsx')

# Load dataset hanya sekali saat aplikasi start
df = pd.read_excel(DATASET_PATH)

# Bersihkan data agar tidak error (hapus nilai tanggal)
for col in ['calories', 'proteins', 'fat', 'carbohydrate']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df = df.dropna(subset=['name']).reset_index(drop=True)

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def get_recommendation(food_name):
    """Cari makanan dalam dataset dan berikan rekomendasi berdasarkan kandungan gizinya"""
    matches = df[df['name'].str.contains(food_name, case=False, na=False)]
    if not matches.empty:
        item = matches.iloc[0]
        calories = item['calories']
        protein = item['proteins']
        fat = item['fat']
        carb = item['carbohydrate']

        # Logika rekomendasi sederhana
        if calories < 100 and carb < 20:
            direkomendasikan = False
            alasan = "Kalori dan karbohidrat terlalu rendah untuk energi pelari"
            saran = "Pilih makanan dengan lebih banyak karbohidrat"
        elif carb > 50 and fat < 10:
            direkomendasikan = True
            alasan = "Sumber energi cepat dari karbohidrat, cocok untuk pelari"
            saran = "Bagus dikonsumsi sebelum latihan"
        else:
            direkomendasikan = True
            alasan = "Gizi seimbang, membantu pemulihan setelah latihan"
            saran = "Konsumsi setelah berlari"

        return {
            "nama_makanan": item['name'],
            "kalori": round(calories, 2) if not pd.isna(calories) else None,
            "protein": round(protein, 2) if not pd.isna(protein) else None,
            "lemak": round(fat, 2) if not pd.isna(fat) else None,
            "karbohidrat": round(carb, 2) if not pd.isna(carb) else None,
            "direkomendasikan": direkomendasikan,
            "alasan": alasan,
            "saran": saran
        }
    else:
        return {
            "nama_makanan": "Tidak ditemukan di dataset",
            "direkomendasikan": False,
            "alasan": "Nama makanan tidak dikenali dalam dataset",
            "saran": "Pastikan nama atau gambar makanan sesuai dataset"
        }

@predict_bp.route('/predict-image', methods=['POST'])
def predict_image():
    if 'file' not in request.files:
        return jsonify({"error": "file tidak ditemukan"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "nama file kosong"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)

        # Gunakan nama file (tanpa ekstensi) untuk deteksi makanan
        food_name = filename.rsplit('.', 1)[0]
        result = get_recommendation(food_name)

        return jsonify(result), 200

    return jsonify({"error": "format file tidak didukung"}), 400
