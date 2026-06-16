#importamos la librería pandas para el manejo de datos
import pandas as pd

#este es el nombre del archivo que queremos cargar 
archivo = "input/cybersecurity_attacks.csv.xls"


#intenamos cargar el archivo en un DataFrame de pandas, 
#primero intentamos con read_excel y si falla, intentamos con read_csv
try:
    df = pd.read_excel(archivo)
except:
    df = pd.read_csv(archivo)


#imprimimos la informacion basica del dataframe para
#entender su estructura y contenido
print("COLUMNAS:")
print(df.columns.tolist())

print("\nPRIMERAS FILAS:")
print(df.head())

print("\nINFORMACIÓN:")
print(df.info())

print("\nVALORES NULOS:")
print(df.isnull().sum())