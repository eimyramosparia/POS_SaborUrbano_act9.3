# ==========================================
# 3. MÓDULO DE PERSISTENCIA CON SQLITE (funciones_bd.py)
# ==========================================
import sqlite3
from datetime import date
from tkinter import INSERT

NOMBRE_BD = "sabor_urbano.db"

def obtener_fecha_actual():
    """Retorna la fecha de hoy en formato texto 'YYYY-MM-DD'."""
    return date.today().isoformat()

def inicializar_bd():
    """Crea la base de datos y la tabla resumen_diario si no existen."""
    conexion = sqlite3.connect(NOMBRE_BD)
    cursor = conexion.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resumen_diario (
            "fecha" TEXT PRIMARY KEY,
            "monto_total" REAL
            PRIMARY KEY("fecha") 
    """)
    
    conexion.commit()
    conexion.close()

def cargar_monto_diario():
    """Consulta el monto guardado para la fecha de hoy. Si no existe, crea el registro en 0.0."""
    hoy = obtener_fecha_actual()
    conexion = sqlite3.connect(NOMBRE_BD)
    cursor = conexion.cursor()
    
    
    cursor.execute("SELECT monto_total FROM resumen_diario WHERE fecha = ?", (hoy,))
    
    fila = cursor.fetchone()
    
    if fila is not None:
        monto = fila[0]
    else:
        
        cursor.execute("INSERT INTO resumen_diario (fecha, monto_total) VALUES (?, ?)", (hoy, 0.0))
        conexion.commit()
        monto = 0.0
        
    conexion.close()
    return monto

def guardar_monto_diario(nuevo_monto):
    """Actualiza el monto_total en la base de datos para la fecha de hoy."""
    hoy = obtener_fecha_actual()
    conexion = sqlite3.connect(NOMBRE_BD)
    cursor = conexion.cursor()
    
    cursor.execute("UPDATE resumen_diario SET monto_total = ? WHERE fecha = ?", (nuevo_monto, hoy))

    conexion.commit()
    conexion.close()