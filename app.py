import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Dispensador Inteligente", page_icon="🐶", layout="wide"
)

st.title("🐶 Monitor del Dispensador Inteligente")

# Controles de prueba en la barra lateral
st.sidebar.header("🎛️ Simulación de Sensores")
peso_plato = st.sidebar.slider("Peso en el plato (g)", 0, 300, 120)

# Lógica calibrada en Tinkercad (umbral de 150 g)
if peso_plato < 150:
  estado_compuerta = "ABIERTA"
  mensaje_compuerta = "🟢 Compuerta ABIERTA (sirviendo alimento)"
else:
  estado_compuerta = "CERRADA"
  mensaje_compuerta = "🔴 Compuerta CERRADA (plato lleno)"

# Distribución principal: cámara a la izquierda, estado a la derecha
col_camara, col_estado = st.columns([2, 1])

with col_camara:
  st.subheader("📷 Ventana de la Cámara")
  st.image(
      "https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?q=80&w=1000&auto=format&fit=crop",
      caption="Vista simulada (luego pones aquí la IP de tu ESP32-CAM)",
      use_container_width=True,
  )

with col_estado:
  st.subheader("🚪 Estado de la Compuerta")
  if estado_compuerta == "ABIERTA":
    st.success(mensaje_compuerta)
  else:
    st.error(mensaje_compuerta)

  st.metric(
      label="Peso actual en el plato",
      value=f"{peso_plato} g",
      delta="Bajo 150 g" if peso_plato < 150 else "Sobre 150 g",
  )

st.divider()

# Esquema de cuánto peso está comiendo el perro
st.subheader("📈 Consumo de alimento (gramos por día)")

datos_consumo = pd.DataFrame({
    "Día": ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"],
    "Gramos comidos": [280, 310, 295, 300, 275, 320, 305],
}).set_index("Día")

st.line_chart(datos_consumo)
