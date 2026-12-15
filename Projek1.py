import os
import json
from datetime import date

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="ZKRH Medika", page_icon="🏥", layout="wide")

FILE = "data_pendaftaran.csv"

KOLOM = [
    "No_Antrean", "Nama", "NIK", "HP", "Jenis_Pasien",
    "Poli", "Dokter", "Tanggal", "Jam", "Keluhan", "Status"
]

JAM = ["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "15:00"]

DOKTER = {
    "Poli Umum": ["dr. Huda Nur Rabbani", "dr. Reza Maulana"],
    "Poli Gigi": ["drg. Risma Syahrani", "drg. Arizal Muhamad Ridwan"],
    "Poli Anak": ["dr. Zhera Al Taqiyya, Sp.A", "dr. Muhammad Faqih Zain"],
    "Poli Kandungan": ["dr. Kurnia Nurisma, Sp.OG", "dr. Muhamad Syamil, Sp.OG"],
}

AWALAN_POLI = {
    "Poli Umum": "U",
    "Poli Gigi": "G",
    "Poli Anak": "A",
    "Poli Kandungan": "K",
}

JADWAL_DOKTER = {
    "Poli Umum": [
        {"Dokter": "dr. Huda Nur Rabbani", "Hari": "Senin - Jumat", "Jam": "08:00 - 12:00"},
        {"Dokter": "dr. Reza Maulana", "Hari": "Senin - Jumat", "Jam": "13:00 - 16:00"},
    ],
    "Poli Gigi": [
        {"Dokter": "drg. Risma Syahrani", "Hari": "Senin, Rabu, Jumat", "Jam": "08:00 - 12:00"},
        {"Dokter": "drg. Arizal Muhamad Ridwan", "Hari": "Selasa, Kamis", "Jam": "08:00 - 12:00"},
    ],
    "Poli Anak": [
        {"Dokter": "dr. Zhera Al Taqiyya, Sp.A", "Hari": "Senin - Kamis", "Jam": "08:00 - 11:00"},
        {"Dokter": "dr. Muhammad Faqih Zain", "Hari": "Selasa, Jumat", "Jam": "13:00 - 15:00"},
    ],
    "Poli Kandungan": [
        {"Dokter": "dr. Kurnia Nurisma, Sp.OG", "Hari": "Senin, Rabu", "Jam": "09:00 - 13:00"},
        {"Dokter": "dr. Muhamad Syamil, Sp.OG", "Hari": "Selasa, Kamis, Sabtu", "Jam": "09:00 - 13:00"},
    ],
}


def baca_data():
    """Membaca data CSV; membuat DataFrame kosong jika file belum tersedia."""
    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        return pd.DataFrame(columns=KOLOM)

    try:
        df = pd.read_csv(FILE, dtype=str).fillna("")
    except (pd.errors.EmptyDataError, pd.errors.ParserError):
        return pd.DataFrame(columns=KOLOM)

    for kolom in KOLOM:
        if kolom not in df.columns:
            df[kolom] = ""

    return df[KOLOM]


def simpan_data(df):
    df.to_csv(FILE, index=False)


def pindah_ke(halaman_tujuan):
    st.session_state["halaman"] = halaman_tujuan


def putar_suara_antrean(nomor, poli):
    """Mengumumkan nomor antrean dan poli tujuan melalui suara browser."""
    nomor_json = json.dumps(str(nomor))
    poli_json = json.dumps(str(poli))

    components.html(
        f"""
        <script>
        const nomor = {nomor_json};
        const poli = {poli_json};

        const ucapan = new SpeechSynthesisUtterance(
            `Nomor antrean ${{nomor}}. Silakan menuju ${{poli}}.`
        );
        ucapan.lang = "id-ID";
        ucapan.rate = 0.9;

        window.speechSynthesis.cancel();
        window.speechSynthesis.speak(ucapan);
        </script>
        """,
        height=0,
    )


st.title("ZKRH Medika")

if "halaman" not in st.session_state:
    st.session_state["halaman"] = "Beranda"

halaman = st.sidebar.radio(
    "Pilih halaman",
    ["Beranda", "Poli", "Nomor", "Konfirmasi"],
    key="halaman",
)


if halaman == "Beranda":
    st.header("Selamat datang!!")
    st.write(
        """
        Rumah Sakit ZKRH Medika merupakan tempat pelayanan kesehatan
        yang hadir untuk membantu masyarakat dalam mendapatkan pemeriksaan
        dan pelayanan medis.

        Kami menyediakan pelayanan kesehatan umum, konsultasi kesehatan,
        serta bantuan bagi masyarakat yang membutuhkan penanganan kesehatan.

        Dengan lingkungan yang nyaman dan pelayanan yang ramah, kami berusaha
        memberikan pengalaman berobat yang baik bagi setiap pengunjung.
        """
    )

    st.image(
        "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d",
        caption="Rumah Sakit ZKRH Medika",
        use_container_width=True,
    )

    st.write("---")
    st.write(
        """
        **Nama Tempat:** Rumah Sakit ZKRH Medika

        **Alamat:** Jalan Melati Raya No. 25, Jakarta

        **Jam Operasional:** Senin - Sabtu, 08.00 - 20.00 WIB

        **Telepon:** 0812-3456-7890
        """
    )

    st.write("---")
    st.subheader("Layanan Rumah Sakit")
    col1, col2, col3 = st.columns(3)
    col1.info("**Pemeriksaan Umum**")
    col2.info("**Konsultasi**")
    col3.info("**Pelayanan Medis**")

    st.write(
        "Rumah Sakit ZKRH Medika siap menjadi tempat pelayanan kesehatan "
        "yang nyaman dan mudah dijangkau masyarakat."
    )
    st.caption("© 2026 Rumah Sakit ZKRH Medika")

    st.button(
        "Lanjut daftar",
        use_container_width=True,
        type="primary",
        on_click=pindah_ke,
        args=("Poli",),
        key="tombol_daftar",
    )


elif halaman == "Poli":
    st.title("🏥 Pendaftaran Pasien")
    st.image(
        "https://aviat.id/wp-content/uploads/2024/08/asian-chinese-female-customer-standing-and-looking-on-receptionist.jpg",
        caption="Rumah Sakit ZKRH Medika",
        use_container_width=True,
    )

    st.subheader("Pendaftaran")

    poli = st.selectbox("Poli tujuan", list(DOKTER))
    dokter = st.selectbox("Dokter", DOKTER[poli])

    with st.form("form_pendaftaran", clear_on_submit=True):
        nama = st.text_input("Nama lengkap")
        nik = st.text_input("NIK (16 digit)", max_chars=16)
        hp = st.text_input("No HP")
        jenis = st.radio("Jenis pasien", ["Umum", "BPJS"], horizontal=True)
        tgl = st.date_input("Tanggal berobat", min_value=date.today())
        jam = st.selectbox("Jam kunjungan", JAM)
        keluhan = st.text_area("Keluhan")
        kirim = st.form_submit_button("Daftar")

    if kirim:
        df = baca_data()
        tgl_str = tgl.strftime("%Y-%m-%d")

        if not nama.strip() or not hp.strip():
            st.error("Nama dan No HP wajib diisi.")
        elif not nik.isdigit() or len(nik) != 16:
            st.error("NIK harus 16 digit angka.")
        elif (
            (df["NIK"] == nik)
            & (df["Tanggal"] == tgl_str)
            & (df["Poli"] == poli)
        ).any():
            st.warning("Anda sudah terdaftar di poli dan tanggal yang sama.")
        elif (
            (df["Tanggal"] == tgl_str)
            & (df["Dokter"] == dokter)
            & (df["Jam"] == jam)
        ).any():
            st.warning("Jam tersebut sudah terisi, silakan pilih jam lain.")
        else:
            awalan = AWALAN_POLI[poli]
            jumlah = (
                (df["Tanggal"] == tgl_str)
                & (df["Poli"] == poli)
            ).sum()
            nomor = f"{awalan}-{jumlah + 1:03d}"

            data_baru = {
                "No_Antrean": nomor,
                "Nama": nama.strip().title(),
                "NIK": nik,
                "HP": hp.strip(),
                "Jenis_Pasien": jenis,
                "Poli": poli,
                "Dokter": dokter,
                "Tanggal": tgl_str,
                "Jam": jam,
                "Keluhan": keluhan.strip(),
                "Status": "Menunggu",
            }

            df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)
            simpan_data(df)

            st.success(f"Berhasil! Nomor antrean Anda: {nomor}")

            bukti = (
                f"No Antrean: {nomor}\n"
                f"Nama: {nama.strip().title()}\n"
                f"{poli} - {dokter}\n"
                f"{tgl_str} jam {jam}"
            )

            st.download_button(
                "Unduh bukti",
                data=bukti,
                file_name=f"bukti_{nomor}.txt",
                mime="text/plain",
            )


elif halaman == "Nomor":
    st.title("📊 Data Antrean & Jadwal Dokter")
    st.write("Pantau status antrean dan lihat jadwal dokter.")

    menu_pilihan = st.radio(
        "Pilih Informasi:",
        ["Status Antrean Pasien", "Jadwal Dokter"],
    )

    df = baca_data()

    if menu_pilihan == "Status Antrean Pasien":
        st.subheader("Daftar Status Antrean")

        pilih_tgl = st.date_input("Pilih tanggal", value=date.today())
        tgl_str = pilih_tgl.strftime("%Y-%m-%d")

        if df.empty:
            st.warning("Belum ada data pendaftaran pasien.")
        else:
            data_tgl = df[df["Tanggal"] == tgl_str]

            if data_tgl.empty:
                st.info(f"Tidak ada pasien terdaftar pada tanggal {tgl_str}.")
            else:
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total Pasien", len(data_tgl))
                col2.metric("Menunggu", (data_tgl["Status"] == "Menunggu").sum())
                col3.metric("Sedang Dipanggil", (data_tgl["Status"] == "Dipanggil").sum())
                col4.metric("Selesai", (data_tgl["Status"] == "Selesai").sum())

                st.dataframe(
                    data_tgl[
                        [
                            "No_Antrean", "Nama", "Poli", "Dokter",
                            "Jam", "Jenis_Pasien", "Status"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True,
                )

    else:
        st.subheader("Jadwal Semua Dokter")
        st.write("Silakan lihat jadwal dokter sebelum melakukan pendaftaran.")
        st.markdown("---")

        for nama_poli, daftar_dokter in JADWAL_DOKTER.items():
            st.markdown(f"### {nama_poli}")
            for item in daftar_dokter:
                st.info(
                    f"**Dokter:** {item['Dokter']}\n\n"
                    f"**Hari:** {item['Hari']} | **Jam:** {item['Jam']}"
                )


elif halaman == "Konfirmasi":
    st.info("Terima kasih telah menggunakan layanan kami.")
    st.header("Konfirmasi & Rekap Pendaftaran")

    if "pesan" in st.session_state:
        st.success(st.session_state.pop("pesan"))

    # Suara diputar setelah status berhasil disimpan dan halaman direrun.
    if "nomor_dipanggil" in st.session_state:
        nomor_dipanggil = st.session_state.pop("nomor_dipanggil")
        poli_dipanggil = st.session_state.pop("poli_dipanggil", "")
        putar_suara_antrean(nomor_dipanggil, poli_dipanggil)

    df = baca_data()

    if df.empty:
        st.warning("Belum ada data pendaftaran pasien.")
        st.button(
            "Ke halaman pendaftaran",
            type="primary",
            on_click=pindah_ke,
            args=("Poli",),
            key="ke_poli_kosong",
        )
    else:
        st.subheader("Rekap Data")

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Total", len(df))
        c2.metric("Menunggu", (df["Status"] == "Menunggu").sum())
        c3.metric("Dipanggil", (df["Status"] == "Dipanggil").sum())
        c4.metric("Selesai", (df["Status"] == "Selesai").sum())
        c5.metric("Dibatalkan", (df["Status"] == "Dibatalkan").sum())

        f1, f2 = st.columns(2)
        pilihan_tanggal = ["Semua"] + sorted(
            nilai for nilai in df["Tanggal"].unique() if nilai
        )
        pilihan_poli = ["Semua"] + sorted(
            nilai for nilai in df["Poli"].unique() if nilai
        )

        pilih_tgl = f1.selectbox("Filter tanggal", pilihan_tanggal)
        pilih_poli = f2.selectbox("Filter poli", pilihan_poli)

        tampil = df.copy()

        if pilih_tgl != "Semua":
            tampil = tampil[tampil["Tanggal"] == pilih_tgl]

        if pilih_poli != "Semua":
            tampil = tampil[tampil["Poli"] == pilih_poli]

        tampil_aman = tampil.copy()
        tampil_aman["NIK"] = tampil_aman["NIK"].apply(
            lambda nilai: (
                f"{nilai[:4]}********{nilai[-4:]}"
                if len(nilai) >= 8
                else "*" * len(nilai)
            )
        )

        st.dataframe(
            tampil_aman,
            use_container_width=True,
            hide_index=True,
        )

        st.download_button(
            "Unduh rekap (CSV)",
            data=tampil.to_csv(index=False).encode("utf-8"),
            file_name="rekap_pendaftaran.csv",
            mime="text/csv",
        )

        st.markdown("---")
        st.subheader("Konfirmasi Pasien")

        if tampil.empty:
            st.info("Tidak ada data pada filter ini.")
        else:
            indeks_pilihan = st.selectbox(
                "Pilih pendaftaran",
                options=tampil.index.tolist(),
                format_func=lambda i: (
                    f"{df.at[i, 'No_Antrean']} | {df.at[i, 'Nama']} | "
                    f"{df.at[i, 'Tanggal']} {df.at[i, 'Jam']} | "
                    f"{df.at[i, 'Status']}"
                ),
            )

            pasien = df.loc[indeks_pilihan]

            st.info(
                f"**Nomor antrean:** {pasien['No_Antrean']}\n\n"
                f"**Nama:** {pasien['Nama']} | **HP:** {pasien['HP']} | "
                f"**Jenis:** {pasien['Jenis_Pasien']}\n\n"
                f"**Poli:** {pasien['Poli']} | **Dokter:** {pasien['Dokter']}\n\n"
                f"**Jadwal:** {pasien['Tanggal']} jam {pasien['Jam']}\n\n"
                f"**Keluhan:** {pasien['Keluhan'] or '-'}\n\n"
                f"**Status saat ini:** {pasien['Status']}"
            )

            status_pilihan = ["Menunggu", "Dipanggil", "Selesai", "Dibatalkan"]

            status_baru = st.selectbox(
                "Ubah status menjadi",
                status_pilihan,
                index=(
                    status_pilihan.index(pasien["Status"])
                    if pasien["Status"] in status_pilihan
                    else 0
                ),
            )

            if st.button(
                "Simpan konfirmasi",
                type="primary",
                key="simpan_konfirmasi",
            ):
                status_lama = pasien["Status"]
                df.at[indeks_pilihan, "Status"] = status_baru
                simpan_data(df)

                st.session_state["pesan"] = (
                    f"Status {pasien['No_Antrean']} ({pasien['Nama']}) "
                    f"diubah menjadi {status_baru}."
                )

                if status_baru == "Dipanggil" and status_lama != "Dipanggil":
                    st.session_state["nomor_dipanggil"] = pasien["No_Antrean"]
                    st.session_state["poli_dipanggil"] = pasien["Poli"]
                else:
                    st.session_state.pop("nomor_dipanggil", None)
                    st.session_state.pop("poli_dipanggil", None)

                st.rerun()
