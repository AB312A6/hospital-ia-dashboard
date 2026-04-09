import requests
import streamlit as st
from supabase import create_client, Client
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="Predicción de Estancia - Dashboard", layout="wide")

# Credenciales (Las mismas que ya usas)
SUPABASE_URL = "https://fdenvynzbqtvsfgydoup.supabase.co"
SUPABASE_KEY = "sb_publishable_9mO-HdzQEArbYUrSO99jDQ_QftlT1WT"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

st.title("🏥 Dashboard de Inteligencia de Negocios - Salud")
st.markdown("Historial de reportes generados por la Red Neuronal")

# Función para listar archivos del bucket
def listar_archivos():
    try:
        archivos = supabase.storage.from_('reportes').list()
        return archivos
    except Exception as e:
        st.error(f"Error al conectar con Supabase: {e}")
        return []

# --- BARRA LATERAL (Historial) ---
st.sidebar.header("📋 Historial de Archivos")
lista = listar_archivos()

# Separar PDFs de Imágenes
pdfs = [f['name'] for f in lista if f['name'].endswith('.pdf')]
imagenes = [f['name'] for f in lista if f['name'].endswith('.png')]

# --- CUERPO PRINCIPAL ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📊 Gráficas de Evaluación")
    if imagenes:
        seleccion_img = st.selectbox("Selecciona una gráfica para ver:", imagenes)
        url_img = supabase.storage.from_('reportes').get_public_url(seleccion_img)
        st.image(url_img, caption=f"Análisis: {seleccion_img}")
    else:
        st.info("No hay imágenes en la nube.")

with col2:
    st.subheader("📄 Reportes PDF")
    if pdfs:
        seleccion_pdf = st.selectbox("Selecciona un reporte:", pdfs)
        url_pdf = supabase.storage.from_('reportes').get_public_url(seleccion_pdf)
        
        # --- NUEVA FORMA DE DESCARGAR ---
        try:
            response = requests.get(url_pdf)
            st.download_button(
                label="📥 Descargar PDF para Ver",
                data=response.content,
                file_name=seleccion_pdf,
                mime="application/pdf"
            )
            st.success("Haz clic arriba para abrir el reporte correctamente.")
        except:
            st.markdown(f'[🔗 Enlace directo al archivo]({url_pdf})')
    else:
        st.info("No hay reportes generados aún.")

# --- SECCIÓN EXTRA: MÉTRICAS ---
st.divider()
st.subheader("📈 Resumen de Desempeño")
m1, m2, m3 = st.columns(3)
m1.metric("F1-Score Promedio", "0.917", "Meta: 0.85")
m2.metric("Umbral de Decisión", "0.600", "Optimizado")
m3.metric("Estado del Modelo", "Producción", "Cloud-ready")