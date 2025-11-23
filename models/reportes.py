import cx_Oracle
from db_oracle import get_connection
from tkinter import messagebox

def call_report_proc(proc_name, params=None):
    """
    Helper genérico para llamar a procedimientos almacenados que devuelven un cursor.
    """
    conn = get_connection()
    if conn is None:
        return []
    
    cursor = None
    try:
        cursor = conn.cursor()
        # Variable para el REF CURSOR de salida
        out_cursor = conn.cursor()
        
        # Preparamos los parámetros: los de entrada + el cursor de salida al final
        args = (params or []) + [out_cursor]
        
        cursor.callproc(proc_name, args)
        
        # Recuperamos los datos del cursor de salida
        rows = out_cursor.fetchall()
        return rows

    except cx_Oracle.Error as e:
        messagebox.showerror("Error de Reporte", f"Error al ejecutar {proc_name}:\n{e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if conn:
            try:
                # Asumiendo que db_oracle usa pool, debemos liberar
                # Si db_oracle.py no expone el pool, usamos close() que en cx_Oracle SessionPool libera.
                conn.close() 
            except:
                pass

# -----------------------------------------------------------------------------
# FUNCIONES ESPECÍFICAS PARA CADA REPORTE
# -----------------------------------------------------------------------------

def reporte_citas_medico(id_medico):
    return call_report_proc("SP_REPORTE_CITAS_MEDICO", [id_medico])

def reporte_historial_paciente(id_paciente):
    return call_report_proc("SP_REPORTE_HISTORIAL_PACIENTE", [id_paciente])

def reporte_medicos_especialidad(especialidad):
    return call_report_proc("SP_REPORTE_MEDICOS_ESPECIALIDAD", [especialidad])

def reporte_top_medicos():
    return call_report_proc("SP_REPORTE_TOP_MEDICOS", [])

def reporte_citas_rango(fecha_inicio, fecha_fin):
    # fecha_inicio y fecha_fin deben ser objetos datetime o strings en formato correcto si la BD lo espera
    # cx_Oracle maneja datetime de python a DATE de oracle automáticamente
    return call_report_proc("SP_REPORTE_CITAS_RANGO", [fecha_inicio, fecha_fin])

def reporte_horarios_disponibles(id_medico):
    return call_report_proc("SP_REPORTE_HORARIOS_DISPONIBLES", [id_medico])

def reporte_estadistica_estados():
    return call_report_proc("SP_REPORTE_ESTADISTICA_ESTADOS", [])

def reporte_pacientes_inactivos():
    return call_report_proc("SP_REPORTE_PACIENTES_INACTIVOS", [])

def reporte_auditoria(limite=50):
    return call_report_proc("SP_REPORTE_AUDITORIA", [limite])

def reporte_ingresos_mes(mes, anio):
    return call_report_proc("SP_REPORTE_INGRESOS_MES", [mes, anio])
