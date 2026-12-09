import heapq


# cari jalur terpendek dari awal ke tujuan pakai dijkstra
# return: (jarak_terpendek, list_node_jalur)
def dijkstra(graph, awal, tujuan):
    jarak = {node: float("inf") for node in graph}
    jarak[awal] = 0
    sebelumnya = {}
    visited = set()

    # isi heap: (jarak sementara, nama node)
    antrian = [(0, awal)]

    while antrian:
        jarak_sekarang, node_sekarang = heapq.heappop(antrian)

        # kalau node ini udah pernah diproses, skip aja
        if node_sekarang in visited:
            continue
        visited.add(node_sekarang)

        if node_sekarang == tujuan:
            break

        for tetangga, bobot in graph[node_sekarang].items():
            if tetangga in visited:
                continue

            jarak_baru = jarak_sekarang + bobot
            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                sebelumnya[tetangga] = node_sekarang
                heapq.heappush(antrian, (jarak_baru, tetangga))

    # backtrack dari tujuan ke awal lalu balik listnya
    jalur = []
    curr = tujuan
    while curr is not None:
        jalur.append(curr)
        curr = sebelumnya.get(curr)
    jalur.reverse()

    return round(jarak[tujuan], 2), jalur


# mode 1: jalan sesuai urutan yang dipilih user
def rute_sesuai_urutan(graph, titik_awal, daftar_tujuan):
    posisi_sekarang = titik_awal
    urutan_kunjungan = [titik_awal]
    detail_ruas = []
    total_jarak = 0.0

    for tujuan in daftar_tujuan:
        jarak_ruas, jalur_ruas = dijkstra(graph, posisi_sekarang, tujuan)
        detail_ruas.append({
            "dari": posisi_sekarang,
            "ke": tujuan,
            "jarak": jarak_ruas,
            "jalur": jalur_ruas,
        })
        total_jarak += jarak_ruas
        urutan_kunjungan.append(tujuan)
        posisi_sekarang = tujuan

    return urutan_kunjungan, detail_ruas, round(total_jarak, 2)


# mode 2: greedy (nearest neighbor), selalu ambil tujuan terdekat dari posisi sekarang
def rute_greedy(graph, titik_awal, daftar_tujuan):
    posisi_sekarang = titik_awal
    belum_dikunjungi = list(daftar_tujuan)
    urutan_kunjungan = [titik_awal]
    detail_ruas = []
    total_jarak = 0.0

    while belum_dikunjungi:
        tujuan_terdekat = None
        jarak_terdekat = float("inf")
        jalur_terdekat = []

        # cek jarak dijkstra ke semua tujuan yang masih tersisa
        for kandidat in belum_dikunjungi:
            jarak_kandidat, jalur_kandidat = dijkstra(graph, posisi_sekarang, kandidat)
            if jarak_kandidat < jarak_terdekat:
                jarak_terdekat = jarak_kandidat
                tujuan_terdekat = kandidat
                jalur_terdekat = jalur_kandidat

        detail_ruas.append({
            "dari": posisi_sekarang,
            "ke": tujuan_terdekat,
            "jarak": jarak_terdekat,
            "jalur": jalur_terdekat,
        })
        total_jarak += jarak_terdekat
        urutan_kunjungan.append(tujuan_terdekat)

        posisi_sekarang = tujuan_terdekat
        belum_dikunjungi.remove(tujuan_terdekat)

    return urutan_kunjungan, detail_ruas, round(total_jarak, 2)