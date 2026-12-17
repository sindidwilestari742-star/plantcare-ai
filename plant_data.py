"""Data panduan perawatan, keamanan, dan referensi ilmiah untuk 5 kelas PLANTCARE AI."""

JURNAL_REFERENSI = {
    "jasmine_2023": {
        "penulis": "Jasmine, F., Hartati, R. M., & Firmansyah, E. (2023)",
        "judul": "Pengaruh Intensitas Penyinaran dan Komposisi Media Tanam terhadap Pertumbuhan Aglaonema Varietas Dud Unyamanee",
        "jurnal": "Agroista: Jurnal Agroteknologi, 7(1), 18–25",
        "url": "https://doi.org/10.55180/agi.v7i1.430",
        "catatan": "Menunjukkan Aglaonema tumbuh lebih baik pada naungan tinggi (intensitas rendah sekitar 15% dengan paranet) serta media gembur campuran cocopeat, arang sekam, dan kompos.",
    },
    "kwon_light_2015": {
        "penulis": "Kwon, K. J., & Park, B. J. (2015)",
        "judul": "Effects of Light Intensity on Growth and Leaf Color of Indoor Foliage Plants",
        "jurnal": "Flower Research Journal, 23(2), 92–97",
        "url": "https://doi.org/10.11623/frj.2015.23.2.16",
        "catatan": "Menguji respons intensitas cahaya pada tanaman indoor termasuk Dieffenbachia (Daun Bahagia) dan Epipremnum aureum (Sirih Gading).",
    },
    "kwon_irrigation_2015": {
        "penulis": "Kwon, K. J., Jung, H. H., & Park, B. J. (2015)",
        "judul": "Effects of Irrigation Frequency on Growth Responses of Indoor Foliage Plants",
        "jurnal": "Journal of Korean Society for People, Plants, and Environment, 18(5), 379–385",
        "url": "https://doi.org/10.11628/ksppe.2015.18.5.379",
        "catatan": "Menunjukkan penyiraman 1 kali seminggu memberi pertumbuhan optimal bagi Dieffenbachia dan Sirih Gading serta mencegah busuk akibat terlalu basah.",
    },
    "hematharshini_2019": {
        "penulis": "Hematharshini, A., & Seran, T. H. (2019)",
        "judul": "Effect of Leaf Segments and Potting Media on Plant Performance of Sansevieria trifasciata Hort. ex Prain Grown under Ex vitro Conditions",
        "jurnal": "Turkish Journal of Agriculture - Food Science and Technology, 7(11), 1743–1747",
        "url": "https://doi.org/10.24925/turjaf.v7i11.1743-1747.2394",
        "catatan": "Menjelaskan perawatan Sansevieria trifasciata (Lidah Mertua) di tempat teduh parsial (50%), penyiraman secukupnya agar pangkal tidak busuk, dan media tanah : kompos (1:1).",
    },
}

DATA_TANAMAN = {
    "aglaonema": {
        "kode": "aglaonema",
        "nama": "Aglaonema",
        "nama_ilmiah": "Aglaonema spp.",
        "nama_lain": "Sri Rezeki",
        "ikon": "bi-flower1",
        "ringkasan": "Tanaman hias daun populer dengan corak hijau, perak, atau merah yang cantik untuk teras teduh dan dalam ruangan.",
        "perawatan": {
            "cahaya": "Letakkan di tempat teduh atau cahaya tidak langsung (seperti teras beratap atau dekat jendela berkerai). Hindari matahari terik langsung agar daun tidak pucat atau terbakar.",
            "penyiraman": "Siram secukupnya saat lapisan atas media terasa mulai kering (sekitar 2–3 hari sekali). Jangan sampai pot tergenang air karena batang Aglaonema mudah busuk akar.",
            "media_tanam": "Gunakan media yang gembur, ringan, dan cepat mengalirkan air, seperti campuran cocopeat, arang sekam, dan kompos (perbandingan 1:1:1 atau 2:1:1).",
        },
        "keamanan": {
            "tingkat": "warning",
            "judul": "Perhatian Keamanan: Anak Kecil & Hewan Peliharaan",
            "manusia": "Getahnya mengandung kristal kalsium oksalat yang dapat membuat kulit sensitif gatal dan mulut terasa perih jika tergigit anak-anak. Cuci tangan setelah merawat atau memangkas daun.",
            "hewan": "Beracun ringan–sedang bagi kucing dan anjing jika daunnya dikunyah (dapat memicu iritasi mulut, air liur berlebih, atau muntah). Letakkan di tempat yang sulit dijangkau.",
        },
        "referensi": ["jasmine_2023"],
    },
    "daun_bahagia": {
        "kode": "daun_bahagia",
        "nama": "Daun Bahagia",
        "nama_ilmiah": "Dieffenbachia spp.",
        "nama_lain": "Dieffenbachia / Sri Rezeki Besar",
        "ikon": "bi-tree",
        "ringkasan": "Tanaman berdaun lebar berwarna hijau dengan corak bercak putih atau kuning pucat yang membuat ruangan tampak segar.",
        "perawatan": {
            "cahaya": "Menyukai cahaya terang tidak langsung (dekat jendela yang terang atau teras teduh). Terlalu gelap membuat corak pudar, sedangkan matahari langsung siang hari membuat daun stres.",
            "penyiraman": "Siram teratur sekitar 1 kali seminggu atau saat 2–3 cm bagian atas tanah mengering. Hindari menyiram berlebihan karena terlalu becek berisiko membuat tanaman layu/busuk.",
            "media_tanam": "Gunakan media tanam yang gembur dan memiliki drainase baik, seperti campuran tanah taman, kompos, dan sekam bakar agar kelembapan terjaga tanpa menggenang.",
        },
        "keamanan": {
            "tingkat": "danger",
            "judul": "Peringatan Penting: Hati-hati Getah & Jauhkan dari Anak/Hewan",
            "manusia": "Seluruh bagian tanaman mengandung kristal kalsium oksalat dan enzim yang cukup iritatif. Jika tergigit atau tertelan, dapat menyebabkan rasa terbakar hebat dan pembengkakan di mulut/lidah. Gunakan sarung tangan saat memotong batang/daun.",
            "hewan": "Beracun bagi kucing dan anjing apabila tertelan atau dikunyah (memicu iritasi mulut, susah menelan, dan muntah). Wajib ditempatkan di area tinggi atau di luar jangkauan balita dan hewan peliharaan.",
        },
        "referensi": ["kwon_light_2015", "kwon_irrigation_2015"],
    },
    "lidah_mertua": {
        "kode": "lidah_mertua",
        "nama": "Lidah Mertua",
        "nama_ilmiah": "Sansevieria trifasciata",
        "nama_lain": "Snake Plant / Pedang-pedangan",
        "ikon": "bi-brightness-high",
        "ringkasan": "Tanaman berdaun tebal dan tegak yang sangat bandel, cocok bagi pemula, serta dikenal membantu menyerap polutan udara ruangan.",
        "perawatan": {
            "cahaya": "Sangat fleksibel: tumbuh baik di cahaya terang tidak langsung maupun naungan ringan (sekitar 50%), serta masih tahan di ruangan bercahaya sedang.",
            "penyiraman": "Hemat air! Cukup siram saat media benar-benar kering (sekitar 1–2 minggu sekali), jaga agar tanah hanya sedikit lembap dan tidak becek supaya pangkal daun tidak membusuk.",
            "media_tanam": "Wajib memakai media yang sangat poros/cepat tiris, misalnya campuran tanah dan kompos (1:1) ditambah pasir malang atau sekam bakar.",
        },
        "keamanan": {
            "tingkat": "warning",
            "judul": "Perhatian Keamanan: Aman Disentuh, Waspada untuk Hewan",
            "manusia": "Relatif aman disentuh sehari-hari saat menyiram atau mengelap daun, namun tetap tidak untuk dikonsumsi dan sebaiknya jauhkan dari anak kecil yang suka menggigit daun.",
            "hewan": "Mengandung senyawa saponin yang bersifat racun ringan–sedang bagi kucing dan anjing jika tergigit/tertelan (dapat menimbulkan mual, muntah, atau diare).",
        },
        "referensi": ["hematharshini_2019"],
    },
    "sirih_gading": {
        "kode": "sirih_gading",
        "nama": "Sirih Gading",
        "nama_ilmiah": "Epipremnum aureum",
        "nama_lain": "Golden Pothos",
        "ikon": "bi-heart-pulse",
        "ringkasan": "Tanaman merambat atau gantung berdaun bentuk hati yang mudah hidup, cepat rimbun, dan toleran terhadap berbagai kondisi ruangan.",
        "perawatan": {
            "cahaya": "Cocok di cahaya sedang hingga terang tidak langsung. Jika cahaya terlalu gelap, corak kuning/putih pada daunnya akan memudar menjadi hijau polos.",
            "penyiraman": "Siram sekitar 1 kali seminggu saat permukaan tanah mulai mengering. Sirih Gading sangat toleran, tetapi usahakan pot berlubang agar air berlebih bisa keluar.",
            "media_tanam": "Gunakan campuran tanah gembur, kompos, dan sekam/cocopeat. Bisa juga dipelihara dalam vas air bersih (hidroponik) dengan mengganti airnya tiap 1 minggu sekali.",
        },
        "keamanan": {
            "tingkat": "warning",
            "judul": "Perhatian Keamanan: Anak Kecil & Hewan Peliharaan",
            "manusia": "Mengandung kristal kalsium oksalat. Umumnya aman disentuh, tetapi getahnya bisa menyebabkan iritasi mulut atau tenggorokan bila daun tertelan oleh anak kecil.",
            "hewan": "Beracun bagi kucing dan anjing jika dikunyah atau tertelan (dapat menyebabkan iritasi mulut, air liur berlebih, dan muntah). Cocok diletakkan sebagai tanaman gantung agar aman.",
        },
        "referensi": ["kwon_light_2015", "kwon_irrigation_2015"],
    },
    "tidak_dikenali": {
        "kode": "tidak_dikenali",
        "nama": "Tanaman Tidak Dikenali",
        "nama_ilmiah": "Di luar 4 kelas utama",
        "nama_lain": "Jenis lain / Gambar belum jelas",
        "ikon": "bi-question-circle",
        "ringkasan": "Foto yang diunggah terdeteksi bukan merupakan salah satu dari 4 tanaman hias utama (Aglaonema, Daun Bahagia, Lidah Mertua, atau Sirih Gading), atau ciri daunnya belum tertangkap jelas.",
        "perawatan": {
            "cahaya": "Belum dapat memastikan kebutuhan cahaya spesifik karena jenis tanaman belum termasuk dalam 4 kelas yang dikenali model.",
            "penyiraman": "Sebagai langkah aman sementara, cek kelembapan tanah dengan jari sebelum menyiram agar tanaman tidak kekeringan maupun tergenang.",
            "media_tanam": "Pastikan pot memiliki lubang pembuangan air di bagian bawah supaya akar tanaman tetap sehat sampai jenisnya dipastikan.",
        },
        "keamanan": {
            "tingkat": "secondary",
            "judul": "Saran Keamanan Sementara",
            "manusia": "Karena jenis tanaman belum teridentifikasi, hindari menyentuh getahnya secara langsung dan jangan biarkan anak-anak memetik atau menggigit daunnya.",
            "hewan": "Jauhkan tanaman yang belum diketahui jenisnya dari jangkauan kucing atau anjing untuk mencegah risiko keracunan.",
        },
        "referensi": [],
    },
}

DAFTAR_TANAMAN_LIST = [
    DATA_TANAMAN["aglaonema"],
    DATA_TANAMAN["daun_bahagia"],
    DATA_TANAMAN["lidah_mertua"],
    DATA_TANAMAN["sirih_gading"],
    DATA_TANAMAN["tidak_dikenali"],
]

