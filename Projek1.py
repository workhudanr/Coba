import streamlit as st
import pandas as pd
import os
from datetime import date
st.title("ZKRH Medika")

halaman = st.sidebar.radio("Pilih halaman",["Beranda", "Poli", "Nomor", "Konfirmasi"], key="halaman")
def pindah_ke(Poli):
    st.session_state.halaman = Poli

if halaman == "Beranda":
    st.header("Selamat datang!!.")
    st.write("""
        Rumah Sakit ZKRH Medika merupakan tempat pelayanan
        kesehatan yang hadir untuk membantu masyarakat
        dalam mendapatkan pemeriksaan dan pelayanan medis.
    
        Kami menyediakan pelayanan kesehatan umum,
        konsultasi kesehatan, serta bantuan bagi masyarakat
        yang membutuhkan penanganan kesehatan.
    
        Dengan lingkungan yang nyaman dan pelayanan
        yang ramah, kami berusaha memberikan pengalaman
        berobat yang baik bagi setiap pengunjung.
        """)
    st.image(
            "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d",
            caption="Rumah Sakit ZKRH Medika",
            use_container_width=True
        )
    st.write("---")
    st.write("""
        **Nama Tempat:** Rumah Sakit ZKRH Medika
    
        **Alamat:** Jalan Melati Raya No. 25, Jakarta
    
        **Jam Operasional:** Senin - Sabtu, 08.00 - 20.00 WIB
    
        **Telepon:** 0812-3456-7890
        """)
    st.write("---")
    st.subheader("Layanan Rumah Sakit")
    col1, col2, col3 = st.columns(3)

    with col1:
            st.info("**Pemeriksaan Umum**")
    
    with col2:
        st.info("**Konsultasi**")
    
    with col3:
        st.info("**Pelayanan Medis**")

    st.write("""
        Rumah Sakit ZKRH Medika siap menjadi tempat pelayanan
        kesehatan yang nyaman dan mudah dijangkau masyarakat.
        """)
    
    st.caption("© 2026 Rumah Sakit ZKRH Medika")
    kon = st.container
    st.button("Lanjut daftar", use_container_width=True, type="primary", key="Tombol daftar", on_click=pindah_ke, args=("Poli",))

elif halaman == "Poli":
    st.subheader("Pendaftaran")
    FILE = "data_pendaftaran.csv"
    Kolom = ["No_Antrean", "Nama", "NIK", "HP", "Jenis_Pasien", "Poli", "Dokter","Tanggal", "Jam", "Keluhan", "Status"]
    JAM = ["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "15:00"]
    DOKTER = {
    "Poli Umum": ["dr. Huda Nur Rabbani", "dr. Reza Maulana"],
    "Poli Gigi": ["drg. Risma Syahrani", "drg. Arizal Muhamad Ridwan"],
    "Poli Anak": ["dr. Zhera Al Taqiyya, Sp.A", "dr. Muhammad Faqih Zain"],
    "Poli Kandungan": ["dr. Kurnia Nurisma, Sp.OG", "dr. Muhamad Syamil, Sp.OG"],
}
    df = pd.read_csv(FILE, dtype=str) if os.path.exists(FILE) else pd.DataFrame(columns=Kolom)

    poli = st.selectbox("Poli tujuan", list(DOKTER))
    dokter = st.selectbox("Dokter", DOKTER[poli])

    with st.form("daftar", clear_on_submit=True):
        nama = st.text_input("Nama lengkap")
        nik = st.text_input("NIK (16 digit)", max_chars=16)
        hp = st.text_input("No HP")
        jenis = st.radio("Jenis pasien", ["Umum", "BPJS"], horizontal=True)
        tgl = st.date_input("Tanggal berobat", min_value=date.today())
        jam = st.selectbox("Jam kunjungan", JAM)
        keluhan = st.text_area("Keluhan")
        kirim = st.form_submit_button("Daftar")

    if kirim:
        tgl = str(tgl)
        if not nama.strip() or not hp:
            st.error("Nama dan No HP wajib diisi.")
        elif not nik.isdigit() or len(nik) != 16:
            st.error("NIK harus 16 digit angka.")
        elif ((df.NIK == nik) & (df.Tanggal == tgl) & (df.Poli == poli)).any():
            st.warning("Kamu sudah daftar di poli dan tanggal yang sama.")
        elif ((df.Tanggal == tgl) & (df.Dokter == dokter) & (df.Jam == jam)).any():
            st.warning("Jam itu sudah penuh, pilih jam lain ya.")
        else:
            urut = ((df.Tanggal == tgl) & (df.Poli == poli)).sum() + 1
            nomor = f"{poli[5]}-{urut:03d}"

            df.loc[len(df)] = [nomor, nama.title(), nik, hp, jenis, poli, dokter, tgl, jam, keluhan, "Menunggu"]
            df.to_csv(FILE, index=False)

            st.success(f"Berhasil! Nomor antrean kamu: {nomor}")
            bukti = f"No Antrean: {nomor}\nNama: {nama.title()}\n{poli} - {dokter}\n{tgl} jam {jam}"
            st.download_button("Unduh bukti", bukti, file_name=f"bukti_{nomor}.txt")

elif halaman == "Nomor":

    FILE= "data_pendaftaran.csv"

    JADWAL_DOKTER = {
        "Poli Umum": [
            {"Dokter": "dr. Huda Nur Rabbani", "Hari": "Senin - Jumat", "Jam": "08:00 - 12:00"},
            {"Dokter": "dr. Reza Maulana", "Hari": "Senin - Jumat", "Jam": "13:00 - 16:00"}
        ],
        "Poli Gigi": [
        {"Dokter": "drg. Risma Syahrani", "Hari": "Senin, Rabu, Jumat", "Jam": "08:00 - 12:00"},
        {"Dokter": "drg. Arizal Muhamad Ridwan", "Hari": "Selasa, Kamis", "Jam": "08:00 - 12:00"}
        ],
        "Poli Anak": [
            {"Dokter": "dr. Zherra Al Taqiyya, Sp.A", "Hari": "Senin - Kamis", "Jam": "08:00 - 11:00"},
            {"Dokter": "dr. Muhammad Faqih Zain", "Hari": "Selasa, Jumat", "Jam": "13:00 - 15:00"}
        ],
        "Poli Kandungan": [
            {"Dokter": "dr. Kurmia Nurisma, Sp.OG", "Hari": "Senin, Rabu", "Jam": "09:00 - 13:00"},
            {"Dokter": "dr. Muhamad Syamil, Sp.OG", "Hari": "Selasa, Kamis, Sabtu", "Jam": "09:00 - 13:00"}
        ],
    }
    def baca_data():
        if os.path.exists(FILE):
            df = pd.read_csv(FILE, dtype=str)
            return df.fillna("")          # tidak perlu loop per kolom
        return pd.DataFrame()

    st.title("📊 Data Antrean & Jadwal Dokter")
    st.write("Pantau status antrean dan  lihat informasi mengenai jadwal dokter.")

    menu_pilihan = st.radio("Pilih Informasi:", ["Status Antrean Pasien", "Jadwal Dokter"])

    df = baca_data()

    if menu_pilihan == "Status Antrean Pasien":
        st.subheader("Daftar Status Antrean Hari Ini")
    
        pilih_tgl = st.date_input("Pilih Tanggal", value=date.today())
        tgl_str = pilih_tgl.strftime("%Y-%m-%d")

        if df.empty:
            st.warning("Belum ada data pendaftaran pasien.")
        else:
            data_tgl=df[df["Tanggal"] == tgl_str]
            if data_tgl.empty:
                st.info(f"Tidak ada pasien yang terdaftar pada tanggal {tgl_str}.")
            else:
                total_pasien = len(data_tgl)
                menunggu = len(data_tgl[data_tgl["Status"] == "Menunggu"])
                dipanggil = len(data_tgl[data_tgl["Status"] == "Dipanggil"])
                selesai = len(data_tgl[data_tgl["Status"] == "Selesai"])

                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total Pasien", total_pasien)
                col2.metric("Menunggu", menunggu)
                col3.metric("Sedang Dipanggil", dipanggil)
                col4.metric("Selesai", selesai)

                st.markdown("---")

                st.dataframe(
                    data_tgl[["No_Antrean", "Nama", "Poli", "Dokter", "Jam", "Jenis_Pasien", "Status"]],
                    use_container_width=True
                )

    elif menu_pilihan == "Jadwal Dokter":
        st.subheader(" Jadwal Semua Dokter")
        st.write("Silahkan lihat jadwal dokter di bawah ini sebelum melakukan pendaftaran.")
        st.markdown("---")

        for poli, list_dokter in JADWAL_DOKTER.items() :
            st.markdown(f"### {poli}")

            for item in list_dokter:
                st.info(
                f" **Dokter:** {item['Dokter']}\n\n"
                f" **Hari:** {item['Hari']} | **Jam:** {item['Jam']}"
        ) 
elif halaman == "Konfirmasi":
    st.success("Rekap")
    st.info("terima kasih telah memakai jasa kami")
    FILE = "data_pendaftaran.csv"
    STATUS = ["Menunggu", "Dipanggil", "Selesai", "Dibatalkan"]

    st.header("Konfirmasi & Rekap Pendaftaran")

    # pesan sukses dari konfirmasi sebelumnya (supaya tidak hilang saat rerun)
    if "pesan" in st.session_state:
        st.success(st.session_state.pop("pesan"))

    if not os.path.exists(FILE) or os.path.getsize(FILE) == 0:
        st.warning("Belum ada data pendaftaran pasien.")
        st.button("Ke halaman pendaftaran", type="primary",
                  on_click=pindah_ke, args=("Poli",), key="ke_poli_kosong")
    else:
        df = pd.read_csv(FILE, dtype=str).fillna("")

        # ---------- REKAP ----------
        st.subheader("Rekap Data")

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Total", len(df))
        c2.metric("Menunggu", (df["Status"] == "Menunggu").sum())
        c3.metric("Dipanggil", (df["Status"] == "Dipanggil").sum())
        c4.metric("Selesai", (df["Status"] == "Selesai").sum())
        c5.metric("Dibatalkan", (df["Status"] == "Dibatalkan").sum())

        f1, f2 = st.columns(2)
        pilih_tgl = f1.selectbox("Filter tanggal", ["Semua"] + sorted(df["Tanggal"].unique()))
        pilih_poli = f2.selectbox("Filter poli", ["Semua"] + sorted(df["Poli"].unique()))

        tampil = df.copy()
        if pilih_tgl != "Semua":
            tampil = tampil[tampil["Tanggal"] == pilih_tgl]
        if pilih_poli != "Semua":
            tampil = tampil[tampil["Poli"] == pilih_poli]

        # sembunyikan sebagian NIK di tabel
        tampil_aman = tampil.copy()
        tampil_aman["NIK"] = tampil_aman["NIK"].str[:4] + "********" + tampil_aman["NIK"].str[-4:]

        st.dataframe(tampil_aman, use_container_width=True, hide_index=True)

        st.download_button(
            "Unduh rekap (CSV)",
            tampil.to_csv(index=False),
            file_name="rekap_pendaftaran.csv",
            mime="text/csv",
        )

        st.markdown("---")

        # ---------- KONFIRMASI ----------
        st.subheader("Konfirmasi Pasien")

        if tampil.empty:
            st.info("Tidak ada data pada filter ini.")
        else:
            idx = st.selectbox(
                "Pilih pendaftaran",
                tampil.index,
                format_func=lambda i: (
                    f"{df.at[i, 'No_Antrean']} | {df.at[i, 'Nama']} | "
                    f"{df.at[i, 'Tanggal']} {df.at[i, 'Jam']} | {df.at[i, 'Status']}"
                ),
            )

            p = df.loc[idx]
            st.info(
                f"**Nomor antrean:** {p['No_Antrean']}\n\n"
                f"**Nama:** {p['Nama']}  |  **HP:** {p['HP']}  |  **Jenis:** {p['Jenis_Pasien']}\n\n"
                f"**Poli:** {p['Poli']}  |  **Dokter:** {p['Dokter']}\n\n"
                f"**Jadwal:** {p['Tanggal']} jam {p['Jam']}\n\n"
                f"**Keluhan:** {p['Keluhan'] or '-'}\n\n"
                f"**Status saat ini:** {p['Status']}"
            )

            status_baru = st.selectbox(
                "Ubah status menjadi",
                STATUS,
                index=STATUS.index(p["Status"]) if p["Status"] in STATUS else 0,
            )

            if st.button("Simpan konfirmasi", type="primary", key="simpan_konfirmasi"):
                df.at[idx, "Status"] = status_baru
                df.to_csv(FILE, index=False)
                st.session_state.pesan = f"Status {p['No_Antrean']} ({p['Nama']}) diubah menjadi {status_baru}."
                st.rerun()