import streamlit as st

# Configuración visual
st.set_page_config(page_title="UPA Higueras", page_icon="🏥")

st.title("🏥 Sistema de Valoración - UPA Higueras")

# Formulario
with st.container():
    psq = st.text_input("Psiquiatra evaluador:")
    paciente = st.text_input("Nombre del Paciente:")
    
    st.divider()
    
    riesgo = st.slider("Nivel de riesgo (0 a 10):", 0, 10, 5)
    soporte = st.radio("¿Red de apoyo?", ["Sí (0 pts)", "Parcial (5 pts)", "No (10 pts)"])
    adherencia = st.checkbox("¿Abandono previo de tratamiento? (+5 pts)")

# Lógica al presionar el botón
if st.button("Generar Evaluación"):
    puntos_soporte = 0
    if "Parcial" in soporte: puntos_soporte = 5
    if "No" in soporte: puntos_soporte = 10
    
    puntos_adherencia = 5 if adherencia else 0
    total = riesgo + puntos_soporte + puntos_adherencia
    
    st.subheader(f"Resultado: {total} puntos")
    
    if total >= 15:
        st.error("PRIORIDAD ALTA: Ingreso inmediato.")
    elif 8 <= total < 15:
        st.warning("PRIORIDAD MEDIA: Evaluar hospitalización parcial.")
    else:
        st.success("PRIORIDAD BAJA: Manejo ambulatorio.")