import streamlit as st
import pandas as pd
import numpy as np

# Configuración de la página
st.set_page_config(page_title="Mi Primera App", page_icon="🚀")

# Título y descripción
st.title("Hola, bienvenido a mi demo 👋")
st.write("Esta es una aplicación sencilla para mostrar cómo funciona Streamlit.")

# Entrada de usuario
nombre = st.text_input("¿Cómo te llamas?", "Invitado")

if nombre:
    st.subheader(f"¡Qué bueno verte, {nombre}!")

# Generar datos aleatorios para un gráfico
st.divider()
st.write("Aquí tienes un gráfico de datos aleatorios generado al momento:")

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['Ventas', 'Visitas', 'Clicks']
)

# Mostrar gráfico interactivo
st.line_chart(chart_data)

# Botón de acción
if st.button('¡Haz clic para celebrar!'):
    st.balloons()

    st.success("¡Despliegue exitoso!")
