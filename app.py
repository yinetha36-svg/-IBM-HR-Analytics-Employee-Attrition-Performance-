import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# ---------------------------------------------------
# CONFIGURACIÓN
# ---------------------------------------------------

st.set_page_config(
    page_title="IBM HR Analytics Dashboard",
    layout="wide"
)

# ---------------------------------------------------
# CARGA DE DATOS
# ---------------------------------------------------

@st.cache_data
def cargar_datos():
    return pd.read_csv(
        "WA_Fn-UseC_-HR-Employee-Attrition.csv"
    )

df = cargar_datos()

# Categoría de edad creada en la Tarea 3
df["Age_Category"] = pd.cut(
    df["Age"],
    bins=[17, 30, 43, 60],
    labels=["Jóvenes", "Adultos", "Mayores"]
)

# ---------------------------------------------------
# TITULO
# ---------------------------------------------------

st.title(
    "Dashboard de Rotación de Empleados"
)

st.markdown("""
### IBM HR Analytics Employee Attrition & Performance

Análisis interactivo de factores asociados con la permanencia y rotación de empleados.
""")

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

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

# ---------------------------------------------------
# FILTROS
# ---------------------------------------------------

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

# ---------------------------------------------------
# MÉTRICAS
# ---------------------------------------------------

c1, c2, c3 = st.columns(3)

c1.metric(
    "Registros",
    len(dff)
)

c2.metric(
    "Ingreso promedio ($)",
    round(
        dff["MonthlyIncome"].mean(),
        2
    )
)

c3.metric(
    "Desviación estándar ($)",
    round(
        dff["MonthlyIncome"].std(),
        2
    )
)

# ---------------------------------------------------
# PESTAÑAS
# ---------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "Exploración",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos"
])

# ---------------------------------------------------
# EXPLORACIÓN
# ---------------------------------------------------

with tab1:

    st.subheader(
        "Datos filtrados"
    )

    st.dataframe(dff)

    st.subheader(
        "Resumen estadístico"
    )

    st.dataframe(
        dff.describe()
    )

# ---------------------------------------------------
# VISUALIZACIONES
# ---------------------------------------------------

with tab2:

    st.subheader(
        "Visualizaciones"
    )

    # GRAFICO 1

    fig1, ax1 = plt.subplots(
        figsize=(8, 5)
    )

    sns.countplot(
        data=dff,
        x="Attrition",
        palette="Set2",
        ax=ax1
    )

    ax1.set_title(
        "Empleados que permanecen y abandonan la empresa"
    )

    ax1.set_xlabel(
        "Rotación laboral"
    )

    ax1.set_ylabel(
        "Cantidad de empleados"
    )

    plt.tight_layout()

    st.pyplot(fig1)

    st.caption(
        "La mayoría de los empleados permanece en la organización y una proporción menor presenta rotación laboral."
    )

    # GRAFICO 2

    fig2, ax2 = plt.subplots(
        figsize=(8, 5)
    )

    sns.scatterplot(
        data=dff,
        x="TotalWorkingYears",
        y="MonthlyIncome",
        color="steelblue",
        ax=ax2
    )

    ax2.set_title(
        "Experiencia laboral e ingreso mensual"
    )

    ax2.set_xlabel(
        "Años de experiencia laboral"
    )

    ax2.set_ylabel(
        "Ingreso mensual"
    )

    plt.tight_layout()

    st.pyplot(fig2)

    st.caption(
        "Los empleados con más años de experiencia suelen presentar ingresos mensuales más elevados."
    )

    # GRAFICO 3

    fig3, ax3 = plt.subplots(
        figsize=(10, 6)
    )

    sns.violinplot(
        data=dff,
        x="Age_Category",
        y="MonthlyIncome",
        hue="Age_Category",
        palette="viridis",
        legend=False,
        ax=ax3
    )

    ax3.set_title(
        "Distribución del ingreso mensual por categoría de edad"
    )

    ax3.set_xlabel(
        "Categoría de edad"
    )

    ax3.set_ylabel(
        "Ingreso mensual"
    )

    plt.tight_layout()

    st.pyplot(fig3)

    st.caption(
        "Los empleados de mayor edad presentan una mayor dispersión salarial y los ingresos más altos."
    )

# ---------------------------------------------------
# VALIDACIÓN ESTADÍSTICA
# ---------------------------------------------------

with tab3:

    st.subheader(
        "Validación estadística"
    )

    grupo_no = dff[
        dff["Attrition"] == "No"
    ]["MonthlyIncome"]

    grupo_yes = dff[
        dff["Attrition"] == "Yes"
    ]["MonthlyIncome"]

    if (
        len(grupo_no) >= 2
        and
        len(grupo_yes) >= 2
    ):

        t, p = ttest_ind(
            grupo_no,
            grupo_yes,
            equal_var=False
        )

        promedio_no = grupo_no.mean()

        promedio_yes = grupo_yes.mean()

        st.markdown("""
### Interpretación para audiencia no técnica
""")

        if p < 0.05:

            st.success(
                f"""
Los empleados que permanecen en la empresa presentan un ingreso promedio de ${promedio_no:,.0f}, mientras que los empleados que abandonan la organización presentan un ingreso promedio de ${promedio_yes:,.0f}.

La diferencia observada es suficientemente grande como para considerar que no ocurrió por casualidad. Esto sugiere que el nivel de ingresos podría estar relacionado con la permanencia de los empleados dentro de la organización.

Sin embargo, estos resultados no permiten afirmar que el salario sea la causa directa de la rotación, ya que pueden intervenir otros factores como oportunidades de crecimiento profesional, satisfacción laboral o condiciones de trabajo.
"""
            )

        else:

            st.info(
                """
No se encontraron diferencias suficientemente claras entre los ingresos promedio de ambos grupos.
"""
            )

        with st.expander(
            "Detalle técnico de la prueba"
        ):

            st.write(
                f"Estadístico t = {t:.4f}"
            )

            st.write(
                f"Valor p = {p:.10f}"
            )

            st.write(
                "Nivel de significancia utilizado: 0.05"
            )

    else:

        st.warning(
            """
Con los filtros actuales no existen suficientes registros para realizar la prueba estadística.
"""
        )

# ---------------------------------------------------
# HALLAZGOS
# ---------------------------------------------------

with tab4:

    st.subheader(
        "Hallazgos principales"
    )

    st.markdown("""
### ¿Qué analicé?

Se estudió información de 1470 empleados relacionada con edad, experiencia laboral, ingresos, departamento y permanencia dentro de la organización.

### ¿Qué encontré?

Los empleados con mayor experiencia suelen presentar salarios más altos. Además, quienes permanecen en la empresa registran ingresos promedio superiores a quienes abandonan la organización. También se identificó una fuerte asociación entre el nivel del cargo y el ingreso mensual.

### ¿Qué significa?

Los resultados sugieren que aspectos relacionados con la trayectoria profesional, la experiencia laboral y la compensación económica podrían estar asociados con la permanencia de los empleados dentro de la empresa.

### ¿Qué se recomendaría?

Se recomienda fortalecer los programas de desarrollo profesional, las estrategias de promoción interna y las políticas de compensación para favorecer la retención del talento humano.
""")
