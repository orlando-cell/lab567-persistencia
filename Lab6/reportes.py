# ============================================================
# MODULO DE REPORTES Y BÚSQUEDAS
# Autor: Anthony Rene Terraz Terrones
# ============================================================

def generar_reporte(lista_equipos):
    print("\n--- REPORTE GENERAL ---")
    total = len(lista_equipos)
    disponibles = sum(1 for eq in lista_equipos if eq["estado"] == "Disponible")
    prestados = total - disponibles
    print(f"Total equipos: {total}")
    print(f"Disponibles: {disponibles}")
    print(f"Prestados: {prestados}")