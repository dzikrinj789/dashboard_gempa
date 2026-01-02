import pandas as pd
import geopandas as gpd
import streamlit as st

# Constants
WARNA_KATEGORI = {
    'Mikro (Tidak Terasa, < 2.5)': '#8FBC8F',
    'Ringan (Dirasakan, 2.5 - 5.4)': '#87CEEB',
    'Sedang (5.5 - 6.0)': '#FFD700',
    'Kuat (6.1 - 6.9)': '#FFA500',
    'Besar (7.0 - 7.9)': '#DC143C',
    'Dahsyat (>= 8.0)': '#8B0000'
}

KATEGORI_URUTAN = list(WARNA_KATEGORI.keys())

def klasifikasi_bmkg(mag):
    """
    Mengklasifikasikan gempa berdasarkan magnitudonya sesuai standar umum (BMKG/USGS).
    """
    if mag < 2.5:
        return 'Mikro (Tidak Terasa, < 2.5)'
    elif mag <= 5.4:
        return 'Ringan (Dirasakan, 2.5 - 5.4)'
    elif mag <= 6.0:
        return 'Sedang (5.5 - 6.0)'
    elif mag <= 6.9:
        return 'Kuat (6.1 - 6.9)'
    elif mag <= 7.9:
        return 'Besar (7.0 - 7.9)'
    else:
        return 'Dahsyat (>= 8.0)'

@st.cache_data
def load_data(csv_path='data_gempa_darat.csv', geojson_path='Batas Provinsi 50m.geojson'):
    """
    Memuat data gempa dan data spasial provinsi.
    """
    try:
        # Load CSV
        df = pd.read_csv(csv_path)
        # Convert time column to datetime
        if 'time' in df.columns:
            df['time'] = pd.to_datetime(df['time'], format='ISO8601')

        # Apply classification if 'mag' exists
        if 'mag' in df.columns:
            df['klasifikasi'] = df['mag'].apply(klasifikasi_bmkg)

        # Load GeoJSON
        geojson = gpd.read_file(geojson_path)

        return df, geojson
    except FileNotFoundError as e:
        st.error(f"File tidak ditemukan: {e.filename}. Pastikan file data berada di direktori yang benar.")
        return pd.DataFrame(), gpd.GeoDataFrame()
    except Exception as e:
        st.error(f"Terjadi kesalahan saat memuat data: {str(e)}")
        return pd.DataFrame(), gpd.GeoDataFrame()
