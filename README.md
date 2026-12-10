

# Proyek FP StrukDat Pak Arta — Aplikasi Navigasi Antar Lokasi (Area ITS & Sekitarnya)

- **Nama:** Nandana Moriel B.M.M.
- **NRP:** 5024251031

## Deskripsi Proyek
Aplikasi navigasi multi-tujuan berbasis web menggunakan Python, Streamlit, dan Folium (OpenStreetMap). Pengguna dapat memilih satu titik awal dan beberapa titik tujuan di area Kampus ITS dan sekitarnya, lalu melihat rute yang harus ditempuh.

## Fitur Utama
1. **Sesuai Urutan:** Mengunjungi titik tujuan persis sesuai urutan yang dimasukkan pengguna.
2. **Otomatis (Greedy Algorithm):** Mengabaikan urutan input pengguna. Dari posisi saat ini, aplikasi selalu mencari titik tujuan terdekat berikutnya hingga semua tujuan selesai dikunjungi.
3. **Visualisasi Peta & Rincian Rute:** Menampilkan garis rute pada peta, pin urutan kunjungan, rincian jarak tiap ruas beserta titik perantara yang dilewati, serta total jarak tempuh.

## Cara Kerja Algoritma
- **Graph (`graph_data.py`):** Lokasi direpresentasikan sebagai *node* dan jalan penghubungnya sebagai *edge* berbobot jarak (km) menggunakan *adjacency list*.
- **Dijkstra (`algorithms.py`):** Mencari jalur terpendek antara dua titik di dalam graph menggunakan *priority queue* (`heapq`) dan `visited` set.
- **Greedy Algorithm (`algorithms.py`):** Pada setiap langkah, menghitung jarak Dijkstra dari posisi saat ini ke semua tujuan yang belum dikunjungi, lalu langsung memilih tujuan terdekat (*nearest neighbor*).

## DEMO
https://github.com/user-attachments/assets/8b335d52-6790-49bc-a737-48dc960b5e6e

## LINK STREAMLIT
https://fpstrukdatv2-hdffskbhgugxux2xmlgtih.streamlit.app/
