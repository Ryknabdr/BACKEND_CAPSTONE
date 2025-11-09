from flask import Blueprint, request, jsonify
from db import db
from models.makanan import Makanan
from models.user import User

rekomendasi_bp = Blueprint('rekomendasi', __name__)

@rekomendasi_bp.route('/makanan', methods=['GET'])
def list_makanan():
    makanan = Makanan.query.all()
    hasil = [m.to_dict() for m in makanan]
    return jsonify({"status": "success", "data": hasil})

@rekomendasi_bp.route('/user', methods=['POST'])
def add_user():
    data = request.get_json()
    user = User(
        nama=data['nama'],
        umur=data['umur'],
        berat=data['berat'],
        alergi=data.get('alergi', "")
    )
    db.session.add(user)
    db.session.commit()

    return jsonify({"status": "success", "message": "User berhasil ditambahkan"})

@rekomendasi_bp.route('/rekomendasi', methods=['POST'])
def rekomendasi():
    data = request.get_json()
    jarak = data['jarak']  # jarak lari user (km)

    # contoh logika sederhana
    if jarak >= 5:
        makanan = Makanan.query.filter_by(kategori="pra-lari").all()
    else:
        makanan = Makanan.query.filter_by(kategori="ringan").all()

    hasil = [m.to_dict() for m in makanan]
    return jsonify({"status": "success", "rekomendasi": hasil})
