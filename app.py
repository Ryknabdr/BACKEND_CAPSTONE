from flask import Flask
from db import db
from controllers import rekomendasi_bp
from flask_cors import CORS
from controllers.register_controller import register_bp
from controllers.login_controller import login_bp
from controllers.predict_controller import predict_bp
import os

app = Flask(__name__)
CORS(app)
app.register_blueprint(register_bp)
app.register_blueprint(login_bp)
app.register_blueprint(predict_bp)
app.register_blueprint(rekomendasi_bp, url_prefix="/api")

# konfigurasi database
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/makanan_rekomendasi'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route("/")
def home():
    return {"message": "REST API berjalan"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # membuat tabel otomatis
    app.run(host='0.0.0.0', port=5000, debug=True)
