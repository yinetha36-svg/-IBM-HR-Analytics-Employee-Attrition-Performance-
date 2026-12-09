# Dashboard de Rotación de Empleados
## IBM HR Analytics Employee Attrition & Performance

### Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado en Streamlit a partir del conjunto de datos IBM HR Analytics Employee Attrition & Performance. El objetivo del análisis es identificar patrones relacionados con la rotación de empleados, considerando variables demográficas, laborales y económicas como edad, experiencia profesional, departamento, nivel jerárquico e ingresos mensuales.

El conjunto de datos contiene información de 1470 empleados y 35 variables. Durante el análisis exploratorio se estudiaron relaciones entre variables, diferencias entre empleados que permanecen en la organización y quienes la abandonan, así como la presencia de valores atípicos en los ingresos. El dashboard permite explorar de forma interactiva los datos mediante filtros y visualizaciones dinámicas orientadas a una audiencia no técnica. 【1-41bc43】

### Dataset utilizado

IBM HR Analytics Employee Attrition & Performance (Kaggle)

Archivo utilizado:

WA_Fn-UseC_-HR-Employee-Attrition.csv

### Captura del dashboard

Agregar aquí una captura del dashboard una vez se encuentre publicado.

captura_dashboard.png

### Dashboard publicado en Streamlit

Agregar aquí la URL pública de Streamlit una vez desplegada.

Ejemplo:

https://tu-dashboard.streamlit.app

### Hallazgos principales

- Existe una fuerte asociación entre el nivel del cargo (JobLevel) y el ingreso mensual (MonthlyIncome), con una correlación de 0.9503. 【1-41bc43】
- Los empleados con mayor experiencia laboral suelen presentar ingresos más altos. 【1-41bc43】
- Los empleados que permanecen en la empresa tienen ingresos promedio superiores a quienes abandonan la organización. 【1-41bc43】
- Se identificaron 114 valores atípicos en MonthlyIncome, asociados principalmente a cargos de mayor nivel jerárquico. 【1-41bc43】
- La prueba t indicó diferencias estadísticamente significativas entre los ingresos promedio de quienes permanecen y quienes abandonan la empresa. 【1-41bc43】

### Instalación y ejecución local

1. Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

2. Entrar a la carpeta del proyecto:

```bash
cd IBM-HR-Attrition-Dashboard
```

3. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

4. Ejecutar la aplicación:

```bash
streamlit run app.py
```

5. Abrir en el navegador:

```text
http://localhost:8501
```

### Información del estudiante

**Estudiante:** Ivonne Yineth Barrero Ayala

**Curso:** Programación para el Análisis de Datos (203008069)

**Grupo:** 31

**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)

**Fecha:** Diciembre de 2026
