
import streamlit as st
import pandas as pd
import plotly.express as px

from database import read_data, get_total
from auth import authenticate_user

# ==================================================
# 1. KONFIGURASI HALAMAN
# ==================================================

st.set_page_config(
    page_title="Hospital Enterprise Data System",
    page_icon="🏥",
    layout="wide"
)



# ==================================================
# 2. LOGIN DAN SESSION
# ==================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None


# ==================================================
# 3. HALAMAN LOGIN
# ==================================================

if not st.session_state.logged_in:

    st.title("🏥 Hospital EDS")
    st.subheader("Login Sistem")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if login_button:

            user = authenticate_user(username, password)

            if user:
                st.session_state.logged_in = True
                st.session_state.user = user

                st.rerun()

            else:
                st.error("Username atau password salah.")

    st.stop()



# ==================================================
#  PENGATURAN HAK AKSES
# ==================================================

user = st.session_state.user
role = user["role"]

access_pages = {
    "admin": [
        "Overview Dashboard",
        "Data Sources",
        "ETL & Data Pipeline",
        "Patient Journey Analytics",
        "Hospital Information",
        "Data Integration & Quality",
        "Installation Guide"
    ],

    "petugas": [
        "Overview Dashboard",
        "Data Sources",
        "Patient Journey Analytics",
        "Hospital Information",
        "Installation Guide"
    ],

    "pimpinan": [
        "Overview Dashboard",
        "Patient Journey Analytics",
        "Hospital Information",
        "Installation Guide"
    ],

    "user": [
        "Hospital Information"
    ]
}

allowed_pages = access_pages.get(role, [])

# ==================================================
# 5. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🏥 Hospital EDS")
st.sidebar.markdown("---")

st.sidebar.write(f"Pengguna: **{user['username']}**")
st.sidebar.write(f"Role: **{role.upper()}**")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "PROTOTYPE NAVIGATION",
    allowed_pages
)

# ==================================================
# PEMERIKSAAN HAK AKSES
# ==================================================

if page not in allowed_pages:
    st.error("Anda tidak memiliki akses ke halaman ini.")
    st.stop()

st.sidebar.markdown("---")

if st.sidebar.button("Logout", use_container_width=True):
    st.session_state.logged_in = False
    st.session_state.user = None
    st.rerun()

st.sidebar.caption(
    "Hospital Enterprise Data Integration and Analytics System"
)



# ==================================================
# 3. MAIN CONTENT
# ==================================================
#if page == "Overview Dashboard":

    #st.title("Overview Dashboard")

    # PERTAHANKAN seluruh kode Overview Dashboard kamu di sini

# elif page == "Data Sources":

# ==================================================
# 3. DATA SOURCES
# ==================================================

if page == "Data Sources":

    st.title("Data Sources")

    st.markdown(
        "Halaman ini menampilkan sumber data yang digunakan "
        "dalam Hospital Enterprise Data Integration and Analytics System."
    )

    st.markdown("---")

    # Ringkasan sumber data
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Patient Journey Dataset")
        st.metric("Jumlah File CSV", 6)
        st.metric("Total Records", "1.550")
        st.info("Format Data: CSV")

    with col2:
        st.subheader("API Indonesia - Data Rumah Sakit")
        st.metric("Jumlah File JSON", 1)
        st.metric("Total Records", "1")
        st.info("Format Data: JSON")

    st.markdown("---")

    # Detail file CSV
    st.subheader("1. Patient Journey Dataset")

    patient_sources = pd.DataFrame({
        "Nama File": [
            "patients.csv",
            "admissions.csv",
            "treatments.csv",
            "billing.csv",
            "appointments.csv",
            "providers.csv"
        ],
        "Deskripsi": [
            "Data identitas pasien",
            "Data rawat inap dan penerimaan pasien",
            "Data tindakan dan perawatan pasien",
            "Data tagihan pasien",
            "Data jadwal janji temu pasien",
            "Data tenaga medis atau penyedia layanan"
        ],
        "Jumlah Records": [
            200, 300, 400, 300, 250, 100
        ]
    })

    st.dataframe(
        patient_sources,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # Detail sumber API
    st.subheader("2. API Indonesia - Data Rumah Sakit")

    hospital_source = pd.DataFrame({
        "Informasi": [
            "Nama Sumber",
            "Format Data",
            "Jumlah Records",
            "Tabel Tujuan"
        ],
        "Keterangan": [
            "API Indonesia - Data Rumah Sakit",
            "JSON",
            "1",
            "hospitals"
        ]
    })

    st.dataframe(
        hospital_source,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("3. Integrasi Sumber Data")

    st.write(
        "Kedua sumber data digunakan sebagai input dalam proses "
        "ETL (Extract, Transform, Load). Data CSV dan JSON diekstraksi, "
        "ditransformasi, kemudian dimuat ke dalam database MySQL "
        "dengan nama hospital_eds."
    )

    st.success(
        "Total sumber data: 7 file dengan 1.551 records."
    )



# ==================================================
# 3. FUNGSI BANTU
# ==================================================

def metric_card(title, value):
    st.metric(
        label=title,
        value=f"{value:,}".replace(",", ".")
    )


def show_chart(fig):
    st.plotly_chart(
        fig,
        use_container_width=True
    )


def safe_text_column(df, column):
    if column in df.columns:
        return df[column].fillna("Tidak diketahui")
    return pd.Series(dtype="object")


# ==================================================
# 4. OVERVIEW DASHBOARD
# ==================================================

if page == "Overview Dashboard":

    st.title(
        "Hospital Enterprise Data Integration and Analytics"
    )

    st.write(
        "Dashboard terintegrasi untuk menampilkan informasi "
        "perjalanan pasien dan data rumah sakit."
    )

    st.markdown("---")

    # Mengambil total data dari MySQL
    total_patients = get_total("patients")
    total_admissions = get_total("admissions")
    total_treatments = get_total("treatments")
    total_appointments = get_total("appointments")
    total_hospitals = get_total("hospitals")

    # KPI
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        metric_card("Total Pasien", total_patients)

    with col2:
        metric_card("Admissions", total_admissions)

    with col3:
        metric_card("Treatments", total_treatments)

    with col4:
        metric_card("Appointments", total_appointments)

    with col5:
        metric_card("Rumah Sakit", total_hospitals)

    st.markdown("---")

    # Grafik Admission
    st.subheader("Distribusi Status Admission")

    admission_data = read_data(
        """
        SELECT
            COALESCE(status, 'Tidak diketahui') AS status,
            COUNT(*) AS total
        FROM admissions
        GROUP BY status
        """
    )

    if not admission_data.empty:

        fig_admission = px.pie(
            admission_data,
            names="status",
            values="total",
            hole=0.4,
            title="Distribusi Status Admission"
        )

        show_chart(fig_admission)

    else:
        st.info("Data admission belum tersedia.")

    # Grafik Billing
    st.subheader("Distribusi Status Billing")

    billing_data = read_data(
        """
        SELECT
            COALESCE(status, 'Tidak diketahui') AS status,
            COUNT(*) AS total
        FROM billing
        GROUP BY status
        """
    )

    if not billing_data.empty:

        fig_billing = px.bar(
            billing_data,
            x="status",
            y="total",
            color="status",
            title="Jumlah Billing Berdasarkan Status",
            text="total"
        )

        show_chart(fig_billing)

    else:
        st.info("Data billing belum tersedia.")

    st.markdown("---")

    # Informasi sumber data
    st.subheader("Sumber Data Terintegrasi")

    source_col1, source_col2 = st.columns(2)

    with source_col1:

        st.info(
            "**Patient Journey Dataset**\n\n"
            "Sumber data CSV yang terdiri dari enam tabel "
            "mengenai pasien dan perjalanan pelayanan kesehatan."
        )

    with source_col2:

        st.info(
            "**API Indonesia – Data Rumah Sakit**\n\n"
            "Sumber data JSON yang menyediakan informasi "
            "rumah sakit."
        )


# ==================================================
# 5. PATIENT JOURNEY ANALYTICS
# ==================================================

elif page == "Patient Journey Analytics":

    st.title("Patient Journey Analytics")

    st.write(
        "Analisis data pasien, admission, treatment, "
        "appointment, dan billing."
    )

    # Mengambil data dari MySQL
    patients = read_data("SELECT * FROM patients")
    admissions = read_data("SELECT * FROM admissions")
    treatments = read_data("SELECT * FROM treatments")
    appointments = read_data("SELECT * FROM appointments")
    billing = read_data("SELECT * FROM billing")

    # Menampilkan tabel
    st.subheader("Data Pasien")
    st.dataframe(patients, use_container_width=True)

    st.subheader("Data Admission")
    st.dataframe(admissions, use_container_width=True)

    st.subheader("Data Treatment")
    st.dataframe(treatments, use_container_width=True)

    st.subheader("Data Appointment")
    st.dataframe(appointments, use_container_width=True)

    st.subheader("Data Billing")
    st.dataframe(billing, use_container_width=True)

    # ==================================================
    # PATIENT JOURNEY DATA ANALYTICS
    # ==================================================

    st.divider()
    st.header("Patient Journey Data Analytics")

    # 1. Tren Admission
    st.subheader("1. Tren Jumlah Admission")

    admissions["admission_date"] = pd.to_datetime(
        admissions["admission_date"],
        errors="coerce"
    )

    monthly_admissions = (
        admissions.dropna(subset=["admission_date"])
        .assign(
            month=lambda df:
                df["admission_date"].dt.to_period("M").astype(str)
        )
        .groupby("month")
        .size()
        .reset_index(name="total_admissions")
        .sort_values("month")
    )

    if not monthly_admissions.empty:

        fig_admissions = px.line(
            monthly_admissions,
            x="month",
            y="total_admissions",
            markers=True,
            title="Jumlah Admission per Bulan"
        )

        show_chart(fig_admissions)

    else:
        st.info("Data tanggal admission belum tersedia.")

    # 2. Distribusi Treatment
    st.subheader("2. Distribusi Treatment Berdasarkan Jenis")

    if not treatments.empty:

        treatment_summary = (
            safe_text_column(treatments, "treatment_type")
            .value_counts()
            .reset_index()
        )

        treatment_summary.columns = [
            "treatment_type",
            "total"
        ]

        fig_treatment = px.bar(
            treatment_summary,
            x="treatment_type",
            y="total",
            title="Jumlah Treatment Berdasarkan Jenis",
            text="total"
        )

        show_chart(fig_treatment)

    else:
        st.info("Data treatment belum tersedia.")

    # 3. Distribusi Billing
    st.subheader("3. Distribusi Status Billing")

    if not billing.empty:

        billing_summary = (
            safe_text_column(billing, "status")
            .value_counts()
            .reset_index()
        )

        billing_summary.columns = [
            "status",
            "total"
        ]

        fig_billing = px.pie(
            billing_summary,
            names="status",
            values="total",
            title="Distribusi Status Pembayaran",
            hole=0.4
        )

        show_chart(fig_billing)

    else:
        st.info("Data billing belum tersedia.")

    # 4. Total Nilai Billing
    st.subheader("4. Total Nilai Billing")

    if not billing.empty:

        billing["amount"] = pd.to_numeric(
            billing["amount"],
            errors="coerce"
        )

        billing_amount = (
            billing.dropna(subset=["amount"])
            .assign(
                status=lambda df:
                    df["status"].fillna("Tidak diketahui")
            )
            .groupby("status")["amount"]
            .sum()
            .reset_index()
        )

        if not billing_amount.empty:

            fig_amount = px.bar(
                billing_amount,
                x="status",
                y="amount",
                title="Total Nilai Billing Berdasarkan Status",
                text_auto=True
            )

            show_chart(fig_amount)

        else:
            st.info("Nilai billing belum tersedia.")

    else:
        st.info("Data billing belum tersedia.")


# ==================================================
# 6. HOSPITAL INFORMATION
# ==================================================


elif page == "Hospital Information":

    st.title("Hospital Information")

    st.write(
        "Informasi profil dan kapasitas rumah sakit "
        "berdasarkan data API Indonesia."
    )

    hospitals = read_data(
        "SELECT * FROM hospitals"
    )

    if not hospitals.empty:

        hospital = hospitals.iloc[0]

        # Mengambil informasi utama
        total_hospitals = len(hospitals)

        total_beds = pd.to_numeric(
            hospitals["beds_total"],
            errors="coerce"
        ).fillna(0).sum()

        # KPI
        col1, col2 = st.columns(2)

        with col1:
            metric_card(
                "Total Rumah Sakit",
                total_hospitals
            )

        with col2:
            metric_card(
                "Total Tempat Tidur",
                int(total_beds)
            )

        st.divider()

        # PROFIL RUMAH SAKIT
        st.header("Profil Rumah Sakit")

        st.subheader(
            hospital["name"]
        )

        st.caption(
            f"Kode Rumah Sakit: {hospital['code']}"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Identitas Rumah Sakit")
            st.write("**Jenis:**", hospital["jenis"])
            st.write("**Tipe:**", hospital["hospital_type"])
            st.write("**Kelas:**", hospital["kelas"])
            st.write("**Kepemilikan:**", hospital["ownership"])

        with col2:
            st.markdown("### Lokasi Rumah Sakit")
            st.write("**Provinsi:**", hospital["province_name"])
            st.write("**Kabupaten/Kota:**", hospital["regency_name"])
            st.write("**Latitude:**", hospital["lat"])
            st.write("**Longitude:**", hospital["lng"])

        st.divider()

        # KAPASITAS DAN STATUS
        st.header("Kapasitas dan Status Rumah Sakit")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Tempat Tidur",
                int(total_beds)
            )

        with col2:
            st.write(
                "**Status BLU:**",
                hospital["blu_status"]
            )

        st.divider()

        # TABEL DETAIL
        st.header("Detail Data Rumah Sakit")

        st.dataframe(
            hospitals,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Sumber data: API Indonesia – Data Rumah Sakit. "
            "Data yang tersedia saat ini mencakup "
            f"{total_hospitals} rumah sakit."
        )

    else:
        st.warning(
            "Data rumah sakit belum tersedia."
        )


# ==================================================
# 7. DATA INTEGRATION & QUALITY
# ==================================================

elif page == "Data Integration & Quality":

    st.title("Data Integration & Quality")

    st.write(
        "Ringkasan integrasi data dan kualitas data "
        "dari kedua sumber."
    )

    tables = [
        "patients",
        "admissions",
        "treatments",
        "billing",
        "appointments",
        "providers",
        "hospitals"
    ]

    table_info = []

    # Menghitung kualitas setiap tabel
    for table in tables:

        df = read_data(
            f"SELECT * FROM `{table}`"
        )

        table_info.append({
            "Nama Tabel": table,
            "Jumlah Baris": len(df),
            "Jumlah Kolom": len(df.columns),
            "Duplikat": int(df.duplicated().sum()),
            "Nilai Kosong": int(df.isnull().sum().sum())
        })

    quality_df = pd.DataFrame(table_info)

    # Ringkasan kualitas data
    st.subheader("Ringkasan Data Terintegrasi")

    st.dataframe(
        quality_df,
        use_container_width=True,
        hide_index=True
    )

    # Total seluruh data
    total_rows = quality_df["Jumlah Baris"].sum()
    total_duplicates = quality_df["Duplikat"].sum()
    total_missing = quality_df["Nilai Kosong"].sum()

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("Total Record", int(total_rows))

    with col2:
        metric_card("Total Duplikat", int(total_duplicates))

    with col3:
        metric_card("Total Nilai Kosong", int(total_missing))

    # Grafik jumlah data
    st.subheader("Visualisasi Jumlah Data")

    fig_quality = px.bar(
        quality_df,
        x="Nama Tabel",
        y="Jumlah Baris",
        color="Nama Tabel",
        text="Jumlah Baris",
        title="Jumlah Record pada Setiap Tabel"
    )

    show_chart(fig_quality)

    # Grafik nilai kosong
    st.subheader("Distribusi Nilai Kosong")

    missing_data = []

    for table in tables:
        df = read_data(f"SELECT * FROM `{table}`")

        total_missing = int(df.isna().sum().sum())

        missing_data.append({
            "Nama Tabel": table,
            "Nilai Kosong": total_missing
        })

    # Membuat DataFrame ringkasan
    missing_df = pd.DataFrame(missing_data)

    # Menampilkan grafik
    fig_missing = px.bar(
        missing_df,
        x="Nama Tabel",
        y="Nilai Kosong",
        text="Nilai Kosong",
        title="Jumlah Nilai Kosong pada Setiap Tabel",
        color="Nama Tabel"
    )

    fig_missing.update_traces(
        textposition="outside"
    )

    fig_missing.update_layout(
        xaxis_title="Nama Tabel",
        yaxis_title="Jumlah Nilai Kosong",
        showlegend=False
    )

    st.plotly_chart(
        fig_missing,
        use_container_width=True
    )

    # Menampilkan tabel ringkasan
    st.dataframe(
        missing_df,
        use_container_width=True,
        hide_index=True
    )

    # Kesimpulan kualitas data
    total_missing = int(missing_df["Nilai Kosong"].sum())

    st.info(
        f"Total nilai kosong pada seluruh tabel adalah "
        f"{total_missing} nilai. Nilai kosong terbanyak "
        f"terdapat pada tabel treatments."
    )


# ==================================================
# ETL & DATA PIPELINE
# ==================================================

elif page == "ETL & Data Pipeline":

    st.title("ETL & Data Pipeline")

    st.write(
        "Halaman ini menjelaskan proses Extract, Transform, "
        "dan Load (ETL) yang digunakan untuk mengintegrasikan "
        "data Patient Journey dan data rumah sakit."
    )

    st.markdown("---")

    # OVERVIEW ETL
    st.subheader("Overview ETL Process")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "**1. EXTRACT**\n\n"
            "Mengambil data dari enam file CSV "
            "dan satu file JSON."
        )

    with col2:
        st.warning(
            "**2. TRANSFORM**\n\n"
            "Melakukan pemeriksaan, pembersihan, "
            "dan validasi data."
        )

    with col3:
        st.success(
            "**3. LOAD**\n\n"
            "Memasukkan data yang telah diproses "
            "ke database MySQL."
        )

    st.markdown("---")

    # EXTRACT
    st.subheader("1. Extract - Pengambilan Data")

    st.write(
        "Tahap Extract mengambil data dari sumber CSV "
        "Patient Journey dan file JSON hasil respons API rumah sakit."
    )

    extract_data = pd.DataFrame({
        "Sumber Data": [
            "patients.csv",
            "admissions.csv",
            "treatments.csv",
            "billing.csv",
            "appointments.csv",
            "providers.csv",
            "Data Rumah Sakit"
        ],
        "Format": [
            "CSV", "CSV", "CSV", "CSV",
            "CSV", "CSV", "JSON"
        ],
        "Jumlah Records": [
            200, 300, 400, 300, 250, 100, 1
        ]
    })

    st.dataframe(
        extract_data,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        "Extract berhasil: 7 sumber file dengan total 1.551 records."
    )

    st.markdown("---")

    # TRANSFORM
    st.subheader("2. Transform - Pengolahan Data")

    st.write(
        "Tahap Transform melakukan pemeriksaan dan pengolahan "
        "data sebelum dimasukkan ke database."
    )

    transform_data = pd.DataFrame({
        "Proses": [
            "Pemeriksaan struktur data",
            "Pemeriksaan duplikasi",
            "Pemeriksaan nilai kosong",
            "Validasi relasi data",
            "Transformasi tipe data"
        ],
        "Keterangan": [
            "Memeriksa kolom dan struktur setiap dataset",
            "Memastikan tidak terdapat baris duplikat",
            "Mengidentifikasi nilai yang kosong",
            "Memeriksa hubungan antar tabel",
            "Menyesuaikan tipe data untuk penyimpanan"
        ]
    })

    st.dataframe(
        transform_data,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Hasil transformasi menunjukkan 0 baris duplikat, "
        "51 nilai kosong yang terdeteksi, dan validasi "
        "relasi utama berhasil."
    )

    st.markdown("---")

    # LOAD
    st.subheader("3. Load - Penyimpanan Data")

    st.write(
        "Tahap Load memasukkan hasil pengolahan data "
        "ke dalam database MySQL menggunakan PyMySQL."
    )

    load_data = pd.DataFrame({
        "Informasi": [
            "Database",
            "Jumlah Tabel",
            "Total Records",
            "Metode Koneksi",
            "Status"
        ],
        "Keterangan": [
            "hospital_eds",
            "7 tabel",
            "1.551 records",
            "PyMySQL",
            "Berhasil dimuat"
        ]
    })

    st.dataframe(
        load_data,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        "Load berhasil: seluruh 7 tabel telah dimuat "
        "ke database hospital_eds."
    )

    st.markdown("---")

    # KESIMPULAN
    st.subheader("Kesimpulan ETL")

    st.write(
        "Proses ETL berhasil mengintegrasikan dua sumber data, "
        "yaitu Patient Journey Dataset dan data rumah sakit. "
        "Seluruh data telah disimpan dalam database MySQL "
        "hospital_eds dengan total 1.551 records."
    )


# ==================================================
# INSTALLATION GUIDE
# ==================================================

elif page == "Installation Guide":

    st.title("Installation Guide")

    st.write(
        "Panduan instalasi dan konfigurasi untuk menjalankan "
        "Hospital Enterprise Data Integration and Analytics System."
    )

    st.markdown("---")

    # 1. SYSTEM REQUIREMENTS
    st.subheader("1. System Requirements")

    requirements = pd.DataFrame({
        "Komponen": [
            "Operating System",
            "Programming Language",
            "Database",
            "Development Environment"
        ],
        "Kebutuhan": [
            "Windows",
            "Python 3.14.7",
            "MySQL 8.0.30",
            "Visual Studio Code"
        ]
    })

    st.dataframe(
        requirements,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # 2. LIBRARIES
    st.subheader("2. Required Python Libraries")

    libraries = [
        "streamlit",
        "pandas",
        "plotly",
        "pymysql"
    ]

    for library in libraries:
        st.write(f"- {library}")

    st.markdown("---")

    # 3. PROJECT STRUCTURE
    st.subheader("3. Project Structure")

    st.code("""
UAS_EDS/
│
├── app.py
├── database.py
├── requirements.txt
│
├── data/
│   ├── raw/
│   └── raw_api/
│
└── etl/
    ├── extract.py
    ├── transform.py
    ├── extract_api.py
    ├── transform_api.py
    └── load.py
""", language="text")

    st.markdown("---")

    # 4. INSTALLATION
    st.subheader("4. Installation Steps")

    st.write("**Step 1 - Buka folder proyek**")

    st.code(
    'cd "path_folder_proyek/UAS_EDS"',
    language="powershell"
    )

    st.write("**Step 2 - Install dependencies**")

    st.code(
        "py -m pip install -r requirements.txt",
        language="powershell"
    )

    st.write("**Step 3 - Jalankan MySQL melalui Laragon**")

    st.write(
        "Buka Laragon dan pastikan layanan MySQL sudah berjalan."
    )

    st.write("**Step 4 - Jalankan aplikasi**")

    st.code(
        "py -m streamlit run app.py",
        language="powershell"
    )

    st.markdown("---")

    # 5. DATABASE CONFIGURATION
    st.subheader("5. Database Configuration")

    database_config = pd.DataFrame({
        "Parameter": [
            "Database Name",
            "Host",
            "Port",
            "Username",
            "Password"
        ],
        "Configuration": [
            "hospital_eds",
            "localhost",
            "3306",
            "root",
            "Kosong (tanpa password)"
        ]
    })

    st.dataframe(
        database_config,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # 6. RUN APPLICATION
    st.subheader("6. Run Application")

    st.write(
        "Setelah aplikasi berhasil dijalankan, "
        "buka alamat lokal Streamlit berikut:"
    )

    st.code(
        "http://localhost:8501",
        language="text"
    )

    st.success(
        "Installation guide selesai. "
        "Hospital EDS siap dijalankan setelah "
        "database dan dependencies tersedia."
    )
