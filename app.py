import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

st.set_page_config(
    page_title="IBM HR Analytics Dashboard",
    layout="wide"
)

@st.cache_data
def cargar_datos():
    return pd.read_csv(
        "WA_Fn-UseC_-HR-Employee-Attrition.csv"
    )

df = cargar_datos()

# Categoría de edad creada en la Tarea 3
df["Age_Category"] = pd.cut(
    df["Age"],
    bins=[17,30,43,60],
    labels=["Jóvenes","Adultos","Mayores"]
)

st.title(
    "Dashboard de Rotación de Empleados"
)

st.markdown(
"""
### IBM HR Analytics Employee Attrition & Performance

Análisis interactivo de factores asociados con la permanencia y rotación de empleados.
"""
)

# Sidebar
st.sidebar.header("Filtros")

departamentos = st.sidebar.multiselect(
    "Departamento",
    df["Department"].unique(),
    default=df["Department"].unique()
)

edad = st.sidebar.slider(
    "Edad",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (
        int(df["Age"].min()),
        int(df["Age"].max())
    )
)

dff = df[
    (df["Department"].isin(departamentos))
    &
    (df["Age"].between(edad[0], edad[1]))
]

if dff.empty:
    st.warning(
        "No existen datos para los filtros seleccionados."
    )
    st.stop()

# Métricas

c1,c2,c3 = st.columns(3)

c1.metric(
    "Registros",
    len(dff)
)

c2.metric(
    "Ingreso promedio",
    round(
        dff["MonthlyIncome"].mean(),
        2
    )
)

c3.metric(
    "Desviación estándar",
    round(
        dff["MonthlyIncome"].std(),
        2
    )
)

tab1, tab2, tab3, tab4 = st.tabs([
    "Exploración",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos"
])

with tab1:

    st.subheader(
        "Datos filtrados"
    )

    st.dataframe(dff)

with tab2:

    st.subheader(
        "Visualizaciones"
    )

    fig1, ax1 = plt.subplots()

    sns.countplot(
        data=dff,
        x="Attrition",
        ax=ax1
    )

    ax1.set_title(
        "Empleados que permanecen y abandonan la empresa"
    )

    st.pyplot(fig1)

    fig2, ax2 = plt.subplots()

    sns.scatterplot(
        data=dff,
        x="TotalWorkingYears",
        y="MonthlyIncome",
        ax=ax2
    )

    ax2.set_title(
        "Experiencia laboral e ingreso mensual"
    )

    st.pyplot(fig2)

    fig3, ax3 = plt.subplots()

    sns.violinplot(
        data=dff,
        x="Age_Category",
        y="MonthlyIncome",
        ax=ax3
    )

    ax3.set_title(
        "Ingreso mensual por categoría de edad"
    )

    st.pyplot(fig3)

with tab3:

    st.subheader(
        "Validación estadística"
    )

    grupo_no = dff[
        dff["Attrition"]=="No"
    ]["MonthlyIncome"]

    grupo_yes = dff[
        dff["Attrition"]=="Yes"
    ]["MonthlyIncome"]

    if (
        len(grupo_no) > 2
        and
        len(grupo_yes) > 2
    ):

        t,p = ttest_ind(
            grupo_no,
            grupo_yes
        )

        if p < 0.05:

            st.success(
                "Los ingresos promedio de quienes permanecen y quienes abandonan la empresa son diferentes."
            )

        else:

            st.info(
                "No se encontraron diferencias significativas."
            )

        with st.expander(
            "Detalle técnico"
        ):

            st.write(
                f"t = {t:.4f}"
            )

            st.write(
                f"p = {p:.10f}"
            )

with tab4:

    st.subheader(
        "Hallazgos principales"
    )

    st.markdown(
    """
### ¿Qué analicé?

Se estudió información de empleados relacionada con edad, experiencia laboral, ingresos, departamento y permanencia en la organización.

### ¿Qué encontré?

Los empleados con más experiencia suelen tener mayores ingresos. También se observó que quienes permanecen en la empresa presentan ingresos promedio superiores a quienes la abandonan.

### ¿Qué significa?

Estos resultados sugieren que los factores relacionados con la trayectoria profesional y la remuneración podrían influir en la permanencia de los trabajadores.

### ¿Qué se recomendaría?

Fortalecer programas de crecimiento profesional, promoción interna y estrategias de compensación para mejorar la retención del talento humano.
"""
)
