"""Aplikasi web PLANTCARE AI untuk identifikasi tanaman hias berbasis CNN."""

import json
import os
import sys
import uuid
from pathlib import Path

# Prioritaskan site-packages milik virtual environment agar tidak tertimpa PYTHONPATH eksternal
if sys.prefix != sys.base_prefix:
    venv_site = os.path.join(sys.prefix, "Lib", "site-packages")
    if os.path.isdir(venv_site):
        sys.path.insert(0, venv_site)

import numpy as np
from flask import Flask, abort, render_template, request
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename

from plant_data import DAFTAR_TANAMAN_LIST, DATA_TANAMAN, JURNAL_REFERENSI

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "model_tanaman.keras"
KELAS_PATH = BASE_DIR / "model" / "kelas.json"
UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
IMG_SIZE = (224, 224)
CONFIDENCE_THRESHOLD = 70.0  # Ambang batas (%) untuk peringatan prediksi kurang meyakinkan

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # Maksimal 10 MB

UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

_model_cnn = None
_nama_kelas = None


def muat_model_dan_kelas():
    """Memuat model Keras dan daftar label kelas secara lazy (sekali pakai ulang)."""
    global _model_cnn, _nama_kelas

    if _nama_kelas is None:
        with open(KELAS_PATH, "r", encoding="utf-8") as f:
            _nama_kelas = json.load(f)

    if _model_cnn is None:
        from tensorflow.keras.models import load_model

        _model_cnn = load_model(MODEL_PATH)

    return _model_cnn, _nama_kelas


def prediksi_gambar(filepath: Path):
    """Melakukan preprocessing 224x224 dan inferensi CNN sesuai notebook training."""
    model, nama_kelas = muat_model_dan_kelas()

    with Image.open(filepath) as img_raw:
        img_rgb = img_raw.convert("RGB").resize(IMG_SIZE)
        img_array = np.asarray(img_rgb, dtype=np.float32) / 255.0

    batch_input = np.expand_dims(img_array, axis=0)
    probabilitas = model.predict(batch_input, verbose=0)[0]

    indeks_tertinggi = int(np.argmax(probabilitas))
    kode_terpilih = nama_kelas[indeks_tertinggi]
    confidence = float(probabilitas[indeks_tertinggi]) * 100.0

    semua_prob = sorted(
        [
            {
                "kode": kode,
                "nama": DATA_TANAMAN[kode]["nama"],
                "skor": float(probabilitas[i]) * 100.0,
            }
            for i, kode in enumerate(nama_kelas)
        ],
        key=lambda x: x["skor"],
        reverse=True,
    )

    tanaman = DATA_TANAMAN[kode_terpilih]
    referensi_list = [JURNAL_REFERENSI[ref_id] for ref_id in tanaman["referensi"]]
    kurang_meyakinkan = (confidence < CONFIDENCE_THRESHOLD) or (
        kode_terpilih == "tidak_dikenali"
    )

    return {
        "filename": filepath.name,
        "tanaman": tanaman,
        "confidence": confidence,
        "threshold": int(CONFIDENCE_THRESHOLD),
        "kurang_meyakinkan": kurang_meyakinkan,
        "semua_probabilitas": semua_prob,
        "referensi_list": referensi_list,
    }


@app.errorhandler(413)
def file_terlalu_besar(_error):
    """Menangani file upload yang melebihi batas ukuran maksimal."""
    return (
        render_template(
            "identifikasi.html",
            error_msg="Ukuran foto terlalu besar (maksimal 10 MB). Silakan pilih foto yang lebih kecil.",
            hasil=None,
        ),
        413,
    )


@app.route("/")
def index():
    """Menampilkan halaman awal (beranda) aplikasi PLANTCARE AI."""
    return render_template(
        "index.html",
        daftar_tanaman=DAFTAR_TANAMAN_LIST,
        daftar_referensi=JURNAL_REFERENSI,
    )


@app.route("/tanaman/<kode>")
def detail_tanaman(kode):
    """Menampilkan panduan perawatan dan keamanan untuk salah satu kelas tanaman."""
    tanaman = DATA_TANAMAN.get(kode)
    if tanaman is None:
        abort(404)
    referensi_list = [JURNAL_REFERENSI[ref_id] for ref_id in tanaman["referensi"]]
    return render_template(
        "tanaman_detail.html",
        tanaman=tanaman,
        referensi_list=referensi_list,
    )


@app.route("/identifikasi", methods=["GET", "POST"])
def identifikasi():
    """Menampilkan form upload foto dan memproses identifikasi tanaman dengan CNN."""
    if request.method == "GET":
        return render_template("identifikasi.html", error_msg=None, hasil=None)

    file = request.files.get("foto_tanaman")
    if file is None or not file.filename:
        return render_template(
            "identifikasi.html",
            error_msg="Silakan pilih foto tanaman terlebih dahulu sebelum menekan tombol cek.",
            hasil=None,
        )

    nama_aman = secure_filename(file.filename)
    ekstensi = Path(nama_aman).suffix.lower()
    if ekstensi not in ALLOWED_EXTENSIONS:
        return render_template(
            "identifikasi.html",
            error_msg="Format file tidak didukung. Gunakan foto berformat JPG, JPEG, PNG, atau WEBP.",
            hasil=None,
        )

    nama_unik = f"{uuid.uuid4().hex[:12]}_{nama_aman}"
    lokasi_simpan = UPLOAD_FOLDER / nama_unik
    file.save(lokasi_simpan)

    try:
        hasil = prediksi_gambar(lokasi_simpan)
    except UnidentifiedImageError:
        lokasi_simpan.unlink(missing_ok=True)
        return render_template(
            "identifikasi.html",
            error_msg="File yang diunggah tidak dapat dibaca sebagai gambar. Pastikan file tidak rusak.",
            hasil=None,
        )
    except Exception as exc:
        lokasi_simpan.unlink(missing_ok=True)
        return render_template(
            "identifikasi.html",
            error_msg=f"Terjadi kendala saat memproses gambar: {exc}",
            hasil=None,
        )

    return render_template("identifikasi.html", error_msg=None, hasil=hasil)


if __name__ == "__main__":
    app.run(debug=True)
