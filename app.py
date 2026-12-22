import streamlit as st

st.set_page_config(page_title="Monitor de Comida", page_icon="🐾", layout="wide")

st.title("🐾 Monitor del Dispensador")
st.write("Control y vigilancia en tiempo real.")

# Dividimos la pantalla en dos lados: izquierda (cámara) y derecha (datos y control)
lado_izq, lado_der = st.columns([2, 1])

with lado_izq:
    st.subheader("📷 Cámara en vivo")
    # Por ahora usamos un espacio reservado estilo cámara de seguridad
    st.info("Aquí se verá la transmisión de la cámara cuando la conectes.")
    st.image("https://placehold.co/640x360/1e1e1e/ffffff?text=Vista+de+la+Camara", use_container_width=True)

with lado_der:
    st.subheader("📊 Estado actual")
    
    # Tarjetas con los datos clave
    st.metric(label="Distancia del perro", value="15 cm")
    st.metric(label="Estado de la compuerta", value="Cerrada")
    st.metric(label="Comida servida hoy", value="150 g", delta="Porción normal")
    
    st.write("---")
    st.subheader("🎮 Control manual")
    
    # Botones para controlar la compuerta a mano
    if st.button("Abrir compuerta", use_container_width=True):
        st.success("¡Orden enviada: Compuerta ABIERTA!")
        
    if st.button("Cerrar compuerta", use_container_width=True):
        st.warning("Orden enviada: Compuerta CERRADA")
