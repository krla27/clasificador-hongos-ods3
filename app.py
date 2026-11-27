import pickle
import Orange
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Clasificador Micológico - ODS 3",
    page_icon="🍄",
    layout="centered",
)

st.title("🍄 Clasificador de Hongos Silvestres (ODS 3)")
st.markdown(
    "Herramienta de apoyo basada en **Machine Learning** para determinar si un espécimen "
    "es **comestible (*edible*)** o **venenoso (*poisonous*)** a partir de sus rasgos morfológicos."
)
st.divider()

@st.cache_resource
def cargar_modelo():
    with open("modelo.pkcls", "rb") as archivo:
        return pickle.load(archivo)

try:
    modelo = cargar_modelo()
except FileNotFoundError:
    st.error("No se encontró 'modelo.pkcls'. Coloca app.py en la misma carpeta que modelo.pkcls.")
    st.stop()

st.subheader("1. Registro y validación de características del espécimen")

valores_usuario = {}
col1, col2 = st.columns(2)

for idx, attr in enumerate(modelo.domain.attributes):
    contenedor = col1 if idx % 2 == 0 else col2
    with contenedor:
        if attr.is_continuous:
            valores_usuario[attr.name] = st.number_input(
                label=f"{attr.name} (valor numérico > 0)",
                min_value=0.0,
                value=1.0,
                step=0.1,
            )
        elif attr.is_discrete:
            valores_usuario[attr.name] = st.selectbox(
                label=f"{attr.name}", options=list(attr.values)
            )

st.divider()

if st.button("2. Clasificar Espécimen", type="primary", use_container_width=True):
    errores = [
        nombre
        for nombre, val in valores_usuario.items()
        if isinstance(val, (int, float)) and val <= 0
    ]

    if errores:
        st.warning(
            f"⚠️ Validación fallida: Los siguientes campos numéricos deben ser mayores a 0: {', '.join(errores)}"
        )
    else:
        fila = []
        for attr in modelo.domain.attributes:
            val = valores_usuario[attr.name]
            if attr.is_discrete:
                fila.append(attr.to_val(val))
            else:
                fila.append(float(val))

        tabla_entrada = Orange.data.Table.from_list(modelo.domain, [fila])

        prediccion_idx = modelo(tabla_entrada)[0]
        clase_predicha = modelo.domain.class_var.values[int(prediccion_idx)]
        probabilidades = modelo(tabla_entrada, modelo.Probs)[0]

        st.subheader("3. Resultados del Diagnóstico")

        es_venenoso = str(clase_predicha).lower() in [
            "p",
            "poisonous",
            "venenoso",
            "1",
        ]

        if es_venenoso:
            st.error(
                f"☠️ **ALERTA: HONGO VENENOSO ({clase_predicha})** — NO CONSUMIR. Riesgo de intoxicación."
            )
        else:
            st.success(
                f"✅ **HONGO COMESTIBLE ({clase_predicha})** — Clasificado como seguro según sus atributos."
            )

        df_probs = pd.DataFrame({
            "Categoría": list(modelo.domain.class_var.values),
            "Probabilidad (%)": [
                round(float(p) * 100, 2) for p in probabilidades
            ],
        })
        st.write("**Tabla de probabilidades estimadas:**")
        st.dataframe(df_probs, use_container_width=True, hide_index=True)

        st.write("**Gráfico comparativo de confianza:**")
        st.bar_chart(df_probs.set_index("Categoría"))
