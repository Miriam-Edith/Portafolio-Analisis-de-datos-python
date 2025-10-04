# ------------------- Parte 1: MySQL -------------------
# Librería para conectarse a MySQL
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost",       # cambia por tu host
    user="root",            # cambia por tu usuario
    password="admin", # cambia por tu contraseña
    database="tienda"       # base de datos que creaste
)

cursor = conexion.cursor()

# Consulta SQL
consulta = """
SELECT user_id, SUM(total_pedidos) AS total_pedidos
FROM Pedidos
WHERE total_pedidos > 1500
GROUP BY user_id
ORDER BY total_pedidos DESC;
"""

cursor.execute(consulta)
resultados = cursor.fetchall()

print("----- Resultados MySQL -----")
for user_id, total in resultados:
    print(f"Usuario ID: {user_id}, Total Pedido: ${total:.2f}")

cursor.close()
conexion.close()


# ------------------- Parte 2: MongoDB -------------------
# Librería para conectarse a MongoDB
from pymongo import MongoClient

# Conexión a MongoDB (cambia el URI según tu instalación)
cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["sample_mflix"]
coleccion = db["users"]

# Consulta MongoDB
filtro = {"email": {"$regex": "@gameofthron.es"}}
proyeccion = {"_id": 0, "name": 1, "email": 1}

resultados = coleccion.find(filtro, proyeccion).limit(10)

print("\n----- Resultados MongoDB -----")
for doc in resultados:
    print(f"Nombre: {doc['name']}, Email: {doc['email']}")
