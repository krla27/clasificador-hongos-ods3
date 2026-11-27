# Clasificador de Hongos Silvestres (ODS 3)

Aplicación web desarrollada con **Streamlit** y **Orange Data Mining** para clasificar hongos silvestres como **comestibles (*edible*)** o **venenosos (*poisonous*)** a partir de sus características morfológicas codificadas, alineada con el **Objetivo de Desarrollo Sostenible 3 (Salud y Bienestar)**.

## Aplicación en línea

Accede directamente desde el navegador sin instalar nada:
- **URL:** https://clasificador-hongos-ods3-jty2rnwcqb3r4u4y2d43rq.streamlit.app/

> **Aviso académico:** Esta aplicación es de carácter estrictamente demostrativo y académico. No sustituye la validación de especialistas micológicos ni constituye una recomendación de consumo.

---

## Estructura del repositorio

- `app.py`: Interfaz web en Streamlit que carga el modelo entrenado, valida los datos de entrada y muestra la clasificación con probabilidades y gráfico comparativo.
- `modelo.pkcls`: Modelo de clasificación supervisada entrenado y exportado desde Orange Data Mining (`kNN` / flujo de preprocesamiento numérico).
- `requirements.txt`: Dependencias necesarias para ejecutar el proyecto (`streamlit`, `orange3`, `pandas`).

---

## Variables de entrada del modelo

El modelo recibe los 5 atributos numéricos preprocesados del espécimen:

1. `ring-type`
2. `stem-height`
3. `cap-shape`
4. `gill-attachment`
5. `cap-surface`

### Ejemplos de prueba (extraídos del conjunto de validación)

| Caso | `ring-type` | `stem-height` | `cap-shape` | `gill-attachment` | `cap-surface` | Clase esperada |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Espécimen 1 (`Id_hongo`: 449)** | `0.333333` | `0.117166` | `0.5` | `0.666667` | `1` | Comestible |
| **Espécimen 2 (`Id_hongo`: 1067)** | `0.666667` | `0.229564` | `0.5` | `0.666667` | `0.25` | Venenoso |

---

## Ejecución local (opcional)

Si deseas ejecutar la aplicación localmente en tu computadora con **Python 3.11** y **Anaconda Prompt**:

1. Clonar o descargar este repositorio:
   ```bash
   git clone https://github.com/krla27/clasificador-hongos-ods3.git
   cd clasificador-hongos-ods3
   
