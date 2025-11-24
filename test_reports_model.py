import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

from models import reportes
from db_oracle import init_pool, close_pool

def test_reports():
    print("Inicializando pool...")
    try:
        init_pool()
    except Exception as e:
        print(f"Error iniciando pool (puede que ya esté iniciado o config mal): {e}")
        return

    print("\n--- Probando Reportes ---")

    try:
        print("1. Top Medicos:")
        data = reportes.reporte_top_medicos()
        print(f"   Filas: {len(data)}")
        if data: print(f"   Ejemplo: {data[0]}")

        print("\n2. Estadistica Estados:")
        data = reportes.reporte_estadistica_estados()
        print(f"   Filas: {len(data)}")
        if data: print(f"   Ejemplo: {data[0]}")

        print("\n3. Auditoria (ultimos 5):")
        data = reportes.reporte_auditoria(5)
        print(f"   Filas: {len(data)}")
        if data: print(f"   Ejemplo: {data[0]}")
        
    except Exception as e:
        print(f"ERROR en pruebas: {e}")
    finally:
        close_pool()

if __name__ == "__main__":
    test_reports()
