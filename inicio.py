import mysql.connector

# Creamos la conexión (El "apretón de manos")
conexion = mysql.connector.connect(
  host="localhost",
  user="root",
  password="TuNuevaPassword123",
  database="matriz_proyectos"
)

print("¡Conectado exitosamente desde Python!")