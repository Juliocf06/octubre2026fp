from atraques import *

def test_lee_atraques(ruta_fichero: str) -> list[Atraque]:
    print("Número de registros leídos:", len(ruta_fichero))
    print("\nLos dos primeros registros son:")
    print(ruta_fichero[:2])
    print("\nLos dos últimos registros son:")
    print(ruta_fichero[-2:])

def test_atraques_crucero(atraques:list[Atraque],
crucero: str,
clase: str|None = None,
fecha_inicio: date|None = None,
fecha_fin: date|None = None) -> list[tuple[str,date,int]]:
    print(f"\nLos atraques del crucero {crucero} y clase de alojamiento {clase} entre {fecha_inicio} y {fecha_fin} son:")
    for puerto, fecha, pasajeros in atraques_crucero(atraques, crucero, clase, fecha_inicio, fecha_fin):
        print(f"{puerto} en fecha {fecha} y {pasajeros} pasajeros.")

def test_hay_conflicto_fechas_puerto(atraques: list[Atraque], puerto: str) -> bool:
    res = hay_conflicto_fechas_puerto(atraques, puerto)
    print(f"\nHay conflicto de fechas en {puerto}: {res}")

def test_excursion_mas_popular(atraques:list[Atraque]) -> dict[str, str]:
    for puerto, excursion in excursion_mas_popular(atraques).items():
        print(f"En {puerto} la excursión más popular es {excursion}.")

def test_crucero_menor_tiempo_retorno(atraques:list[Atraque], puerto: str) -> tuple[str,int] | None:
    if crucero_menor_tiempo_retorno(atraques, puerto) == None:
        print(f"No constan retornos del mismo crucero en {puerto}")
    else:
        crucero, dias = crucero_menor_tiempo_retorno(atraques, puerto) 
        print(f"El crucero con menor período de retorno a {puerto} es: {crucero} con {dias} días.")



if "__main__" == __name__:
    fichero = lee_atraques("data/atraques.csv")
    test_lee_atraques(fichero)
    test_atraques_crucero(fichero, "Costa Smeralda")
    test_atraques_crucero(fichero, "Azamara Quest", "primera", date(2026,1,1), date(2026,12,31))
    test_atraques_crucero(fichero, "La Belle de Cadix", "suite", fecha_fin=date(2026,12,31))
    test_atraques_crucero(fichero, "Symphony of the Seas", "balcon", date(2026,1,1))
    test_hay_conflicto_fechas_puerto(fichero, "Puerto de Palma de Mallorca")
    test_hay_conflicto_fechas_puerto(fichero, "Puerto de Sevilla")
    test_excursion_mas_popular(fichero)
    test_crucero_menor_tiempo_retorno(fichero, "Puerto de Barcelona")
    test_crucero_menor_tiempo_retorno(fichero, "Puerto de Sevilla")