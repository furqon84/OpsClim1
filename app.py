import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# =========================
# Load data
# =========================
@st.cache_data
def load_data():
    #df = pd.read_csv("WaveClim4cast.csv")
    url = "https://drive.google.com/uc?export=download&id=1-hOtKjF-nYkXZAP7TtozcMRkH1SyIf_K"
    df = pd.read_csv(url)
    df.iloc[:, 0] = pd.to_datetime(df.iloc[:, 0])  # kolom waktu
    return df

df = load_data()

# =========================
# Judul
# =========================
#st.title("Prakiraan Intra-Musim Tinggi Gelombang Laut")
st.markdown(
    """
    <h1 style="font-size:30px; color:white;">
        Prakiraan Intra-Musim Tinggi Gelombang Laut
    </h1>
    """,
    unsafe_allow_html=True
)

# =========================
# Dropdown lokasi
# =========================
lokasi_list = df.columns[1:]  # semua kolom kecuali waktu
lokasi = st.selectbox("Pilih Lokasi Metos:", lokasi_list)

# =========================
# Plot
# =========================
fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(df.iloc[:, 0], df[lokasi])
tanggal_awal = df.iloc[0, 0].date().strftime("%d-%m-%Y")
ax.set_xlabel(f"Update : {tanggal_awal}")
ax.set_ylabel("Ketinggian Gelombang (m)")
ax.set_title(f"Ketinggian Gelombang Laut - {lokasi}")
ax.grid(True)

# =========================
# Format sumbu X (tanggal saja)
# =========================
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d'))
ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
fig.autofmt_xdate()  # memiringkan label tanggal

# Set batas sumbu X (awal–akhir data)
tanggal_awal = df.iloc[0, 0]
tanggal_akhir = df.iloc[-1, 0]
ax.set_xlim(tanggal_awal, tanggal_akhir)

# =========================
# Keterangan update mulai tanggal
# =========================
#tanggal_awal = df.iloc[0, 0].date()
#st.caption(f"Update mulai tanggal: {tanggal_awal}")













st.pyplot(fig)

st.markdown("### 📄 Unduh Dokumen")

st.markdown(
    """
    <a href="https://drive.google.com/uc?export=download&id=1RDUZl_bAeFhq7mc3Sfv7Jky8bY8-2jPI" 
       target="_blank"
       style="
           display:inline-block;
           padding:10px 15px;
           background-color:#003366;
           color:white;
           text-decoration:none;
           border-radius:5px;
           font-size:14px;
       ">
       ⬇️ Download PDF Prakiraan
    </a>
    """,
    unsafe_allow_html=True
)