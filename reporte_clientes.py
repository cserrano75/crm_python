import mysql.connector

try:
    conexion = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="TuNuevaPassword123",
        database="matriz_proyectos"
    )

    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, empresa, email FROM clientes")
    
    # Recuperamos todos los resultados
    resultados = cursor.fetchall()

    print("\n" + "="*40)
    print("      LISTADO ACTUAL DE CLIENTES")
    print("="*40)

    for (id, nombre, empresa, email) in resultados:
        print(f"ID: {id} | {nombre} | Empresa: {empresa} | Mail: {email}")

    print("="*40)

except mysql.connector.Error as error:
    print(f"Error: {error}")

finally:
    if 'conexion' in locals() and conexion.is_connected():
        cursor.close()
        conexion.close()