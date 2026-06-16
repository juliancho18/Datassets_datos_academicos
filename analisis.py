#pandas para el manejo de datos 
import pandas as pd
#librerías para visualización
import matplotlib.pyplot as plt
#librería para gráficos estadísticos
import seaborn as sns
#os para manejo de archivos y directorios
import os


#configuración de estilo para seaborn
sns.set_style("whitegrid")

#cargamos el dataset
archivo = "input/cybersecurity_attacks.csv.xls"
df = pd.read_csv(archivo)

# Crear carpeta para guardar imágenes
os.makedirs("visualizaciones", exist_ok=True)

# ==========================================
# PREGUNTA 1
# ¿Qué ataques generan mayor impacto?
# ==========================================

ataques = df["Attack Type"].value_counts()


#gráfico de barras para mostrar la frecuencia de cada tipo de ataque
plt.figure(figsize=(10,6))
sns.barplot(
    x=ataques.index,
    y=ataques.values
)
plt.title("Frecuencia de tipos de ataque")
plt.xlabel("Tipo de ataque")
plt.ylabel("Cantidad")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizaciones/ataques_por_tipo.png")
plt.close()

# Severidad por tipo de ataque

#creamos una tabla cruzada para mostrar la severidad por tipo de ataque
tabla = pd.crosstab(
    df["Attack Type"],
    df["Severity Level"]
)

#gráfico de barras apiladas para mostrar la severidad por tipo de ataque
tabla.plot(
    kind="bar",
    stacked=True,
    figsize=(10,6)
)

#configuramos el gráfico
plt.title("Severidad por tipo de ataque")
plt.xlabel("Tipo de ataque")
plt.ylabel("Incidentes")
plt.tight_layout()
plt.savefig("visualizaciones/severidad_por_ataque.png")
plt.close()

# ==========================================
# PREGUNTA 2
# Eficiencia de respuesta
# ==========================================

#acciones tomadas
acciones = df["Action Taken"].value_counts()

#gráfico de barras para mostrar las acciones tomadas
plt.figure(figsize=(8,6))
sns.barplot(
    x=acciones.index,
    y=acciones.values
)

#datos del grafico
plt.title("Acciones tomadas")
plt.xlabel("Acción")
plt.ylabel("Cantidad")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizaciones/acciones_respuesta.png")
plt.close()

#fuente de logs

logs = df["Log Source"].value_counts()


#gráfico de barras para mostrar la fuente de logs
plt.figure(figsize=(8,6))
sns.barplot(
    x=logs.index,
    y=logs.values
)


#datos del grafico
plt.title("Origen de logs")
plt.xlabel("Fuente")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig("visualizaciones/log_source.png")
plt.close()

# ==========================================
# PREGUNTA 3
# Riesgos del negocio
# ==========================================

#creamos una tabla cruzada para mostrar los riesgos del negocio
riesgos = pd.crosstab(
    df["Attack Type"],
    df["Severity Level"]
)

#gráfico de calor para mostrar los riesgos del negocio
plt.figure(figsize=(12,8))
sns.heatmap(
    riesgos,
    annot=True,
    cmap="Reds"
)


#datos del grafico
plt.title("Mapa de calor de riesgos")
plt.tight_layout()
plt.savefig("visualizaciones/riesgos_negocio.png")
plt.close()

print("Análisis finalizado.")
print("Las gráficas fueron guardadas en /visualizaciones")



print("\n" + "="*70)
print("REPORTE EJECUTIVO")
print("="*70)

print("""
1. ¿Qué tipos de ataques generan el mayor impacto operativo y financiero?

Los ataques DDoS, Malware e Intrusion presentan una distribución similar en el conjunto
de datos, lo que evidencia un panorama de amenazas diversificado. Esto sugiere que la
organización debe distribuir sus recursos de ciberseguridad entre múltiples vectores de ataque.

Los ataques DDoS pueden afectar la disponibilidad de los servicios, mientras que Malware
e Intrusion pueden comprometer información crítica y activos tecnológicos.
""")

print("""
2. ¿Qué tan eficiente es el proceso de respuesta ante incidentes y cuáles son los principales
cuellos de botella identificados?

La distribución de acciones tomadas (Blocked, Ignored y Logged) indica la existencia de
mecanismos de respuesta activos. Sin embargo, la presencia de incidentes Ignored representa
un riesgo potencial, ya que algunos eventos pueden no estar siendo tratados oportunamente.

Los principales cuellos de botella identificados son:
- Alto volumen de alertas.
- Posible saturación del equipo de seguridad.
- Eventos registrados sin mitigación efectiva.
- Riesgo asociado a incidentes ignorados.
""")

print("""
3. ¿Cuáles son los riesgos más relevantes para el negocio y qué acciones deberían priorizarse
para su mitigación?

Los riesgos más importantes incluyen:
- Interrupción de servicios por ataques DDoS.
- Compromiso de información mediante Malware.
- Accesos no autorizados por Intrusion.

Acciones recomendadas:
1. Fortalecer mecanismos de detección y bloqueo automático.
2. Priorizar incidentes según severidad.
3. Optimizar la correlación de eventos.
4. Reducir incidentes ignorados.
5. Mantener monitoreo continuo y actualización de controles.
""")

print("="*70)
print("Análisis completado correctamente.")