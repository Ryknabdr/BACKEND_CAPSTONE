from db import db

class Makanan(db.Model):
    __tablename__ = 'makanan'
    
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100))
    kalori = db.Column(db.Integer)
    kategori = db.Column(db.String(50))  # contoh: pra-lari, pasca-lari, recovery

    def to_dict(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "kalori": self.kalori,
            "kategori": self.kategori
        }
