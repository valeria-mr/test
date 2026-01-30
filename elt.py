import pandas as pd
import glob
import os

#EXTRACT
# Definir rutas base para no depender del directorio de ejecición
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Verificar que existen los archivos CSV descargados
archivos = glob.glob(os.path.join(DATA_DIR, "ecommerce_*.csv"))
if not archivos:
    print("No se encontraron los archivos")
else:
    print(f"Archivos encontrados: {len(archivos)}")
    for f in sorted(archivos):
        print(f"  - {os.path.basename(f)}")

# Cargar los CSVs principales
df_orders = pd.read_csv(os.path.join(DATA_DIR, "ecommerce_orders.csv"))
df_order_items = pd.read_csv(os.path.join(DATA_DIR, "ecommerce_order_items.csv"))
df_customers = pd.read_csv(os.path.join(DATA_DIR, "ecommerce_customers.csv"))
df_products = pd.read_csv(os.path.join(DATA_DIR, "ecommerce_products.csv"))

# Explorar
print(f"\n resumen:")
print(f"Orders: {len(df_orders)} filas, {len(df_orders.columns)} columnas")
print(f"Order Items: {len(df_order_items)} filas")
print(f"Customers: {len(df_customers)} filas")
print(f"Products: {len(df_products)} filas")


# Revisión de DataFrame Orders
print("\n Primeras filas de orders:")
print(df_orders.head())

#TRANSFORM
#Detección de nulos
print("Nulos por columna:")
print(df_orders.isnull().sum())


""" 
Para promotion_id el nulo representa que no hubo promoción,
es válido imputar siempre y cuento 0 represente explícitamente
'Sin promoción'

"""
print(df_orders['promotion_id'].value_counts())
df_orders_clean = df_orders.copy()
df_orders_clean['promotion_id'] = df_orders_clean['promotion_id'].fillna(0).astype(int)

"""
Para notes los nulos indican ausencia de comentario, por lo que se podrían 
reemplazar por un 'sin nota' para reportes, pero si son para ML o modelado,
sería mejor mantenerlos vacíos o manteenr null.
"""
print(df_orders_clean['notes'].value_counts())
df_orders_clean['notes'] = df_orders_clean['notes'].fillna('sin nota')

print(df_orders_clean.isnull().sum())

#Detectar duplicados
duplicados = df_orders_clean.duplicated().sum()
print(f"Duplicados encontrados: {duplicados}")

#Corregir tipos de datos
print(df_orders_clean.dtypes)

"""
Como las fechas tienen tipo 'str' debemos corregirlo
"""
df_orders_clean['order_date'] = pd.to_datetime(df_orders_clean['order_date'])

# Verificar
print("\nTipos después de conversión:")
print(df_orders_clean.dtypes)

#Preguntas y respuestas
# PREGUNTA 1: Top 5 clientes por gasto total
# Agrupamos por customer_id y sumamos total_amount
ventas_cliente = df_orders_clean.groupby('customer_id').agg({
  'total_amount': 'sum',
  'order_id': 'count'
}).rename(columns={'total_amount': 'total_gastado', 'order_id': 'cantidad_ordenes'})
ventas_cliente = ventas_cliente.sort_values('total_gastado', ascending=False)
print("Top 5 clientes:")
print(ventas_cliente.head())

# PREGUNTA 2: Evolución mensual de ventas
# Agrupamos por mes y sumamos total_amount
df_orders_clean['mes'] = df_orders_clean['order_date'].dt.to_period('M')
ventas_mes = df_orders_clean.groupby('mes')['total_amount'].sum().reset_index()
ventas_mes.columns = ['mes', 'total_ventas']
print("\n Ventas por mes:")
print(ventas_mes)

#LOAD

#Guardar datos limpios CSV
df_orders_clean.to_csv('output/orders_clean.csv', index=False)

#Métricas en CSV
ventas_cliente.to_csv('output/ventas_por_cliente.csv', index=False)
ventas_mes.to_csv('output/ventas_por_mes.csv', index=False)

print("Archivos CSV guardados en output/")

#Guardar Parquet
df_orders_clean.to_parquet('output/orders_clean.parquet', index=False)

