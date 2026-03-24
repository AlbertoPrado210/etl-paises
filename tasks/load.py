import mysql.connector


def load(data):
    if not data:
        print("No hay datos para cargar.")
        return 0
    
    conn = None
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='MySqlApa210#',
            database='db_g7'
        )
        cursor = conn.cursor()
        
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS pais(
                            id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
                            nombre VARCHAR(255) NOT NULL,
                            capital VARCHAR(255) NOT NULL,
                            region VARCHAR(255),
                            poblacion BIGINT);
                        """)
        
        sql = "INSERT INTO pais (nombre, capital, region, poblacion) VALUES (%s, %s, %s, %s)"
        cursor.executemany(sql, data)
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"{cursor.rowcount} registros insertados.")
        return cursor.rowcount
    except mysql.connector.Error as err:
        print(f"Error en la conexión o inserción: {err}")
        return 0
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()