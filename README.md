# PLANTCARE AI

Aplikasi web identifikasi tanaman hias dan panduan perawatan berbasis **Convolutional Neural Network (CNN)** menggunakan **Python Flask**, **TensorFlow/Keras**, **HTML/CSS**, dan **Bootstrap 5**.

Aplikasi ini dirancang dengan antarmuka sederhana, bersih, bertema hijau-putih, dan ramah bagi pengguna awam (*ibu-ibu friendly*) untuk mengenali 5 kelas tanaman serta memberikan panduan perawatan praktis, peringatan keamanan bagi keluarga dan hewan peliharaan, serta referensi jurnal ilmiah.

---

## Fitur Utama Website

1. **Identifikasi Foto Tanaman Berbasis CNN**
   - Mengunggah foto daun tanaman hias (JPG, JPEG, PNG, WEBP) dengan pratinjau langsung sebelum analisis.
   - Menggunakan model terlatih `model/model_tanaman.keras` (arsitektur **MobileNetV2**) pada input `224 × 224` piksel.
2. **Nama Tanaman & Tingkat Keyakinan (*Confidence*)**
   - Menampilkan nama populer, nama ilmiah, ringkasan, persentase *confidence*, serta perbandingan probabilitas kelima kelas.
3. **Peringatan Prediksi Kurang Meyakinkan**
   - Menampilkan kotak peringatan khusus apabila *confidence* berada di bawah **70%** atau gambar masuk kelas `tidak_dikenali`, disertai saran pengambilan foto ulang yang lebih jelas.
4. **Panduan Perawatan Praktis**
   - Kebutuhan **cahaya**, jadwal **penyiraman**, dan rekomendasi **media tanam** untuk setiap jenis tanaman.
5. **Peringatan Keamanan Manusia & Hewan Peliharaan**
   - Menjelaskan risiko kandungan senyawa seperti **kalsium oksalat** (pada *Aglaonema*, *Dieffenbachia*, dan *Sirih Gading*) maupun **saponin** (pada *Lidah Mertua*) bagi anak-anak, kulit sensitif, kucing, dan anjing.
6. **Referensi Jurnal Ilmiah Terverifikasi**
   - Menyertakan tautan sumber DOI jurnal ilmiah yang menjadi acuan panduan perawatan.

---

## Tangkapan Layar Aplikasi

| Halaman Awal (Beranda) | Halaman Upload Foto |
| :---: | :---: |
| ![Beranda](docs/screenshots/01_beranda.png) | ![Identifikasi](docs/screenshots/02_identifikasi.png) |

| Hasil Prediksi CNN | Panduan Perawatan & Keamanan |
| :---: | :---: |
| ![Hasil Prediksi](docs/screenshots/04_hasil_prediksi.png) | ![Panduan Perawatan](docs/screenshots/03_panduan_perawatan.png) |

---

## Dataset & Dokumentasi Training

- **Sumber Dataset Publik:** [Kaggle — House Plant Species (kacpergregorowicz)](https://www.kaggle.com/datasets/kacpergregorowicz/house-plant-species)
- **Notebook Training:** [`docs/training_tanaman_5_kelas.ipynb`](docs/training_tanaman_5_kelas.ipynb)

### Karakteristik & Pembagian 5 Kelas

Total dataset mentah berjumlah **2.511 foto** RGB sebelum penghapusan duplikat berbasis hash MD5:

| No | Label Kelas (`kelas.json`) | Nama Tampilan | Jumlah Foto Mentah | Keterangan |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `aglaonema` | Aglaonema (Sri Rezeki) | 514 | Tanaman daun bercorak |
| 2 | `daun_bahagia` | Daun Bahagia (*Dieffenbachia*) | 541 | Daun lebar bermotif putih/kuning |
| 3 | `lidah_mertua` | Lidah Mertua (*Sansevieria*) | 711 | Daun tegak memanjang |
| 4 | `sirih_gading` | Sirih Gading (*Epipremnum aureum*) | 243 | Tanaman rambat berdaun bentuk hati |
| 5 | `tidak_dikenali` | Tidak Dikenali | 502 | Sampel campuran spesies lain |

- **Pembersihan & Split:** Duplikat MD5 dan gambar rusak dibuang, lalu dibagi **70% Training**, **15% Validation**, **15% Testing** (380 foto uji).
- **Preprocessing:** Konversi RGB, resize `224 × 224` piksel, normalisasi `rescale = 1./255`, serta pembobotan kelas (`class_weight`).
- **Augmentasi (khusus Training):** `rotation_range=20`, `zoom_range=0.2`, `horizontal_flip=True`.
- **Konfigurasi Training:** Optimizer `Adam`, loss `categorical_crossentropy`, maksimal `20` epoch dengan `EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)`.

---

## Hasil Evaluasi Model (Data Testing, N = 380)

Dua model dibandingkan pada notebook (`CNN_sendiri` vs `MobileNetV2`). Model terbaik dipilih berdasarkan akurasi validasi, yaitu **MobileNetV2**, dan disimpan sebagai `model/model_tanaman.keras`.

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| `CNN_sendiri` (3 blok Conv2D) | 66,05% (251/380) | 62,82% | 63,92% | 63,10% |
| **`MobileNetV2` (Transfer Learning — Terpilih)** | **82,63% (314/380)** | **82,48%** | **82,51%** | **81,75%** |

### Metrik Per Kelas — `MobileNetV2`

| Kelas | Precision | Recall | F1-Score | Jumlah Uji (`support`) |
| :--- | :---: | :---: | :---: | :---: |
| `aglaonema` | 69,00% | 88,46% | 77,53% | 78 |
| `daun_bahagia` | 91,67% | 67,07% | 77,46% | 82 |
| `lidah_mertua` | 91,59% | 91,59% | 91,59% | 107 |
| `sirih_gading` | 74,42% | 86,49% | 80,00% | 37 |
| `tidak_dikenali` | 85,71% | 78,95% | 82,19% | 76 |
| **Weighted Average** | **84,12%** | **82,63%** | **82,65%** | **380** |

### Grafik Kurva, Matriks Konfusi, dan Contoh Uji

| Kurva Akurasi & Loss (`MobileNetV2`) | Matriks Konfusi (`MobileNetV2`) |
| :---: | :---: |
| ![Kurva MobileNetV2](docs/evaluasi/kurva_MobileNetV2.png) | ![Matriks Konfusi MobileNetV2](docs/evaluasi/matriks_konfusi_MobileNetV2.png) |

| Contoh Prediksi Benar | Contoh Prediksi Salah |
| :---: | :---: |
| ![Contoh Benar](docs/evaluasi/contoh_benar.png) | ![Contoh Salah](docs/evaluasi/contoh_salah.png) |

---

## Referensi Jurnal Ilmiah

1. Jasmine, F., Hartati, R. M., & Firmansyah, E. (2023). *Pengaruh Intensitas Penyinaran dan Komposisi Media Tanam terhadap Pertumbuhan Aglaonema Varietas Dud Unyamanee*. Agroista: Jurnal Agroteknologi, 7(1), 18–25. [https://doi.org/10.55180/agi.v7i1.430](https://doi.org/10.55180/agi.v7i1.430)
2. Kwon, K. J., & Park, B. J. (2015). *Effects of Light Intensity on Growth and Leaf Color of Indoor Foliage Plants*. Flower Research Journal, 23(2), 92–97. [https://doi.org/10.11623/frj.2015.23.2.16](https://doi.org/10.11623/frj.2015.23.2.16)
3. Kwon, K. J., Jung, H. H., & Park, B. J. (2015). *Effects of Irrigation Frequency on Growth Responses of Indoor Foliage Plants*. Journal of Korean Society for People, Plants, and Environment, 18(5), 379–385. [https://doi.org/10.11628/ksppe.2015.18.5.379](https://doi.org/10.11628/ksppe.2015.18.5.379)
4. Hematharshini, A., & Seran, T. H. (2019). *Effect of Leaf Segments and Potting Media on Plant Performance of Sansevieria trifasciata Hort. ex Prain Grown under Ex vitro Conditions*. Turkish Journal of Agriculture - Food Science and Technology, 7(11), 1743–1747. [https://doi.org/10.24925/turjaf.v7i11.1743-1747.2394](https://doi.org/10.24925/turjaf.v7i11.1743-1747.2394)

---

## Struktur Repository

```text
plantcare_ai/
├── app.py                              # Server Flask & inferensi model CNN
├── plant_data.py                       # Panduan perawatan, keamanan, & referensi jurnal
├── requirements.txt                    # Dependensi Python
├── Procfile                            # Konfigurasi start command untuk deployment web
├── .gitignore
├── model/
│   ├── kelas.json                      # Daftar 5 label kelas
│   └── model_tanaman.keras             # Model MobileNetV2 terlatih
├── static/
│   ├── css/style.css                   # Styling tema hijau & putih
│   └── uploads/.gitkeep
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── identifikasi.html
│   └── tanaman_detail.html
└── docs/
    ├── Presentasi_PLANTCARE_AI.pptx    # Slide presentasi UAS (4 slide)
    ├── training_tanaman_5_kelas.ipynb  # Notebook pelatihan & evaluasi
    ├── evaluasi/                       # Kurva, matriks konfusi, contoh benar/salah
    └── screenshots/                    # Screenshot tampilan aplikasi web
```

---

## Cara Menjalankan di Komputer Lokal (Windows PowerShell)

```powershell
# 1. Masuk ke folder project
cd plantcare_ai

# 2. (Opsional jika belum ada venv) Buat dan aktifkan virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Pasang seluruh library yang diperlukan
pip install -r requirements.txt

# 4. Jalankan aplikasi Flask
python app.py
```

Buka browser dan kunjungi `http://127.0.0.1:5000`.

---

## Catatan Deployment Online

- File `Procfile` (`web: gunicorn app:app`) telah disediakan bila ingin men-deploy ke platform seperti Render atau Railway (tambahkan `gunicorn` saat deploy Linux).
- Saat presentasi lokal, aplikasi dapat dijalankan langsung di `http://127.0.0.1:5000` atau dibagikan melalui tunnel sementara (misalnya `ngrok http 5000`) untuk mendapatkan tautan web publik.

