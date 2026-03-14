import mysql.connector

try:
    # 1. Configurar la conexión
    conexion = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="TuNuevaPassword123", # <--- Pon aquí tu clave
        database="matriz_proyectos"
    )

    if conexion.is_connected():
        cursor = conexion.cursor()
        
        # 2. Pedir datos por teclado (Como el InputBox de VB6)
        print("--- REGISTRO DE NUEVO CLIENTE ---")
        nombre = input("Nombre del cliente: ")
        empresa = input("Empresa: ")
        email = input("Email: ")

        # 3. La sentencia SQL
        sql = "INSERT INTO clientes (nombre, empresa, email) VALUES (%s, %s, %s)"
        valores = (nombre, empresa, email)

        # 4. Ejecutar y Guardar
        cursor.execute(sql, valores)
        conexion.commit() # Esto es vital para que los cambios se guarden

        print(f"\n✅ ¡Éxito! Se ha guardado a {nombre} de la empresa {empresa}.")

except mysql.connector.Error as error:
    print(f"❌ Error al conectar o insertar: {error}")

finally:
    if 'conexion' in locals() and conexion.is_connected():
        cursor.close()
        conexion.close()
        print("\nConexión cerrada.")