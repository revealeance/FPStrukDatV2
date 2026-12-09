# titik lokasi area ITS dan sekitarnya (lat, lon, kategori)
LOKASI = {
    # area dalam kampus
    "Bundaran ITS": {"lat": -7.2785, "lon": 112.7918, "kategori": "Dalam ITS"},
    "Graha Sepuluh Nopember": {"lat": -7.2768, "lon": 112.7920, "kategori": "Dalam ITS"},
    "Rektorat ITS": {"lat": -7.2818, "lon": 112.7950, "kategori": "Dalam ITS"},
    "Perpustakaan ITS": {"lat": -7.2814, "lon": 112.7966, "kategori": "Dalam ITS"},
    "Masjid Manarul Ilmi": {"lat": -7.2824, "lon": 112.7931, "kategori": "Dalam ITS"},
    "Kantin Pusat ITS": {"lat": -7.2838, "lon": 112.7950, "kategori": "Dalam ITS"},
    "Tower 2 ITS": {"lat": -7.2848, "lon": 112.7963, "kategori": "Dalam ITS"},
    "Teknik Elektro ITS": {"lat": -7.2845, "lon": 112.7933, "kategori": "Dalam ITS"},
    "Asrama Mahasiswa ITS": {"lat": -7.2870, "lon": 112.7920, "kategori": "Dalam ITS"},

    # area luar / sekitar ITS
    "PENS": {"lat": -7.2758, "lon": 112.7938, "kategori": "Sekitar ITS"},
    "Pakuwon City Mall": {"lat": -7.2766, "lon": 112.8036, "kategori": "Sekitar ITS"},
    "Galaxy Mall": {"lat": -7.2756, "lon": 112.7804, "kategori": "Sekitar ITS"},
    "Asrama Haji Sukolilo": {"lat": -7.2842, "lon": 112.7825, "kategori": "Sekitar ITS"},
    "Pasar Keputih": {"lat": -7.2886, "lon": 112.7995, "kategori": "Sekitar ITS"},
    "Terminal Keputih": {"lat": -7.2925, "lon": 112.8012, "kategori": "Sekitar ITS"},
}

# edge antar lokasi (titik A, titik B, estimasi jarak km)
JALUR_JALAN = [
    ("Bundaran ITS", "Graha Sepuluh Nopember", 0.3),
    ("Bundaran ITS", "Rektorat ITS", 0.6),
    ("Bundaran ITS", "Masjid Manarul Ilmi", 0.5),
    ("Bundaran ITS", "Galaxy Mall", 1.6),
    ("Bundaran ITS", "Asrama Haji Sukolilo", 1.5),

    ("Graha Sepuluh Nopember", "PENS", 0.4),
    ("PENS", "Perpustakaan ITS", 0.9),
    ("PENS", "Pakuwon City Mall", 1.4),

    ("Rektorat ITS", "Perpustakaan ITS", 0.3),
    ("Rektorat ITS", "Masjid Manarul Ilmi", 0.3),
    ("Rektorat ITS", "Kantin Pusat ITS", 0.3),

    ("Perpustakaan ITS", "Tower 2 ITS", 0.5),
    ("Perpustakaan ITS", "Pakuwon City Mall", 1.2),

    ("Masjid Manarul Ilmi", "Teknik Elektro ITS", 0.3),
    ("Masjid Manarul Ilmi", "Asrama Haji Sukolilo", 1.3),

    ("Kantin Pusat ITS", "Teknik Elektro ITS", 0.3),
    ("Kantin Pusat ITS", "Tower 2 ITS", 0.2),

    ("Teknik Elektro ITS", "Asrama Mahasiswa ITS", 0.4),
    ("Tower 2 ITS", "Asrama Mahasiswa ITS", 0.6),
    ("Tower 2 ITS", "Pasar Keputih", 0.7),

    ("Asrama Mahasiswa ITS", "Pasar Keputih", 1.0),
    ("Galaxy Mall", "Asrama Haji Sukolilo", 1.2),
    ("Pakuwon City Mall", "Pasar Keputih", 1.6),
    ("Pasar Keputih", "Terminal Keputih", 0.6),
]


# biar gampang ambil (lat, lon) tanpa nulis dict berulang di app.py
def koordinat(nama_lokasi):
    data = LOKASI[nama_lokasi]
    return (data["lat"], data["lon"])


# bikin adjacency list dua arah (undirected)
def buat_graph():
    graph = {nama: {} for nama in LOKASI}
    for asal, tujuan, jarak in JALUR_JALAN:
        graph[asal][tujuan] = jarak
        graph[tujuan][asal] = jarak
    return graph