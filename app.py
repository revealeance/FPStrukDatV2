import streamlit as st
import folium
from streamlit_folium import st_folium

from graph_data import LOKASI, JALUR_JALAN, buat_graph, koordinat
from algorithms import rute_sesuai_urutan, rute_greedy

st.set_page_config(
    page_title="Navigasi Multi Tujuan - ITS",
    layout="wide",
)

st.title("Navigasi Multi Tujuan (Area ITS & Sekitarnya)")
st.caption("Pilih satu titik awal dan beberapa titik tujuan pada panel sebelah kiri.")

graph = buat_graph()
daftar_lokasi = list(LOKASI.keys())

# input user di sidebar
with st.sidebar:
    st.header("Pengaturan Rute")

    titik_awal = st.selectbox(
        "Titik Awal (Jemput)",
        options=daftar_lokasi,
        index=0,
    )

    # titik awal ga boleh muncul lagi di pilihan tujuan
    opsi_tujuan = [loc for loc in daftar_lokasi if loc != titik_awal]
    daftar_tujuan = st.multiselect(
        "Titik Tujuan (pilih lebih dari 1)",
        options=opsi_tujuan,
        placeholder="Pilih beberapa titik tujuan...",
    )

    mode = st.radio(
        "Mode Pencarian Rute",
        options=["Sesuai Urutan", "Otomatis (Greedy Algorithm)"],
    )

    tampilkan_jaringan = st.checkbox("Tampilkan semua garis jalan (graph)", value=True)


# bikin pin bulat berisi huruf/angka pakai html sederhana
# anchor (14, 14) = setengah dari 28px biar titiknya pas di tengah koordinat
def buat_ikon_pin(teks, warna_bg):
    html = f"""
    <div style="
        background-color: {warna_bg};
        color: white;
        font-weight: bold;
        font-size: 13px;
        width: 28px;
        height: 28px;
        border-radius: 50%;
        border: 2px solid white;
        box-shadow: 0 2px 5px rgba(0, 0, 0, 0.35);
        display: flex;
        align-items: center;
        justify-content: center;
    ">{teks}</div>
    """
    return folium.DivIcon(icon_size=(28, 28), icon_anchor=(14, 14), html=html)


def buat_peta(
    titik_awal,
    tampilkan_graph=True,
    urutan_kunjungan=None,
    detail_ruas=None,
    mode_aktif=None,
):
    # center peta di sekitar ITS, pakai positron biar garis rute kelihatan jelas
    peta = folium.Map(
        location=[-7.2825, 112.7940],
        zoom_start=15,
        tiles="CartoDB positron",
    )

    # gambar semua edge graph dasar (abu-abu putus-putus)
    if tampilkan_graph:
        for asal, tujuan, jarak in JALUR_JALAN:
            folium.PolyLine(
                locations=[koordinat(asal), koordinat(tujuan)],
                color="#9CA3AF",
                weight=2,
                opacity=0.6,
                dash_array="5, 5",
                tooltip=f"{asal} ↔ {tujuan} ({jarak} km)",
            ).add_to(peta)

    # gambar semua node sebagai titik kecil
    for nama, info in LOKASI.items():
        warna_titik = "#2563EB" if info["kategori"] == "Dalam ITS" else "#6B7280"
        folium.CircleMarker(
            location=koordinat(nama),
            radius=6,
            color=warna_titik,
            fill=True,
            fill_color=warna_titik,
            fill_opacity=0.85,
            tooltip=f"{nama} ({info['kategori']})",
        ).add_to(peta)

    # gambar garis rute terpilih
    if detail_ruas:
        warna_rute = "#2563EB" if mode_aktif == "Sesuai Urutan" else "#059669"

        for idx, ruas in enumerate(detail_ruas, start=1):
            koordinat_ruas = [koordinat(node) for node in ruas["jalur"]]
            folium.PolyLine(
                locations=koordinat_ruas,
                color=warna_rute,
                weight=5,
                opacity=0.9,
                tooltip=f"Ruas {idx}: {ruas['dari']} → {ruas['ke']} ({ruas['jarak']} km)",
            ).add_to(peta)

    # pin titik awal (A)
    folium.Marker(
        location=koordinat(titik_awal),
        tooltip=f"Titik Awal: {titik_awal}",
        icon=buat_ikon_pin("A", "#16A34A"),
    ).add_to(peta)

    # pin titik tujuan sesuai urutan kunjungan (1, 2, 3, ...)
    if urutan_kunjungan and len(urutan_kunjungan) > 1:
        warna_pin = "#DC2626" if mode_aktif == "Sesuai Urutan" else "#059669"
        for urutan, nama in enumerate(urutan_kunjungan[1:], start=1):
            folium.Marker(
                location=koordinat(nama),
                tooltip=f"Tujuan #{urutan}: {nama}",
                icon=buat_ikon_pin(str(urutan), warna_pin),
            ).add_to(peta)

    return peta


# render peta & hasil
if len(daftar_tujuan) == 0:
    st.info("Pilih minimal 2 titik tujuan di sidebar kiri untuk melihat rute navigasi.")
    peta = buat_peta(titik_awal, tampilkan_graph=tampilkan_jaringan)
    # returned_objects=[] biar peta ga rerun terus tiap digeser/zoom
    st_folium(peta, use_container_width=True, height=540, returned_objects=[])
else:
    if len(daftar_tujuan) == 1:
        st.warning("Tips: Pilih lebih dari 1 titik tujuan agar fitur multi-tujuan dan algoritma Greedy lebih terlihat.")

    if mode == "Sesuai Urutan":
        urutan, detail_ruas, total_jarak = rute_sesuai_urutan(graph, titik_awal, daftar_tujuan)
    else:
        urutan, detail_ruas, total_jarak = rute_greedy(graph, titik_awal, daftar_tujuan)

    peta = buat_peta(
        titik_awal,
        tampilkan_graph=tampilkan_jaringan,
        urutan_kunjungan=urutan,
        detail_ruas=detail_ruas,
        mode_aktif=mode,
    )
    st_folium(peta, use_container_width=True, height=500, returned_objects=[])

    st.divider()
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader(f"Urutan Kunjungan ({mode})")
        st.write(" → ".join(urutan))

    with col2:
        st.metric(label="Total Jarak Tempuh", value=f"{total_jarak} km")

    st.subheader("Rincian Jarak Tiap Ruas")
    data_tabel = []
    for i, ruas in enumerate(detail_ruas, start=1):
        data_tabel.append({
            "Ruas": i,
            "Dari": ruas["dari"],
            "Ke": ruas["ke"],
            "Jalur yang Dilewati": " → ".join(ruas["jalur"]),
            "Jarak (km)": ruas["jarak"],
        })

    st.dataframe(data_tabel, hide_index=True, use_container_width=True)