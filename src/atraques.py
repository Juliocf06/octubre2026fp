from collections import defaultdict, Counter
from datetime import datetime, date
from typing import NamedTuple
import csv

Atraque = NamedTuple("Atraque", [
("id_atraque", int),
("puerto_atraque", str),
("nombre_crucero", str),
("naviera", str),
("fecha_atraque", date),
("pasajeros_totales", int),
("pasajeros_por_clase", dict[str, int]),
("excursiones", list[str]),
("tasa_ocupacion", float)
])

def lee_atraques(ruta_fichero: str) -> list[Atraque]:
    with open(ruta_fichero, "rt", encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        lista = []
        for id_atraque, puerto_atraque, nombre_crucero, naviera, fecha_atraque, pasajeros_totales, pasajeros_por_clase, excursiones, tasa_ocupacion in lector:
            id_atraque = int(id_atraque)
            puerto_atraque = str(puerto_atraque)
            nombre_crucero = str(nombre_crucero)
            naviera = str(naviera)
            fecha_atraque = parsea_fecha(fecha_atraque)
            pasajeros_totales = int(pasajeros_totales)
            pasajeros_por_clase = parsea_clases(pasajeros_por_clase)
            excursiones = parsea_excursiones(excursiones)
            tasa_ocupacion = float(tasa_ocupacion)
            tupla = Atraque(id_atraque, puerto_atraque, nombre_crucero, naviera, fecha_atraque, pasajeros_totales, pasajeros_por_clase, excursiones, tasa_ocupacion)
            lista.append(tupla)
        return lista
    
def parsea_fecha(fecha:str) -> date:
    return datetime.strptime(fecha, "%Y-%m-%d").date()

def parsea_clases(pasajeros_por_clase: str) -> dict[str, int]:
    res = dict()
    string_limpio = pasajeros_por_clase.replace("{", "").replace("}", "").strip()
    pares = string_limpio.split(",")
    for p in pares:
        pares_limpios = parsea_clase(p)
        res[pares_limpios[0]] = int(pares_limpios[1])
    return res

def parsea_clase(clase:str):
    lista = []
    par = clase.split(":")
    for p in par:
        a = p.replace("'", "").strip()
        lista.append(a)
    return lista
    
def parsea_excursiones(excursiones: str) -> list[str]:
    res = []
    string_limpio = excursiones.replace("[", "").replace("]", "").replace("'", "").strip()
    elementos = string_limpio.split(",")
    for e in elementos:
        res.append(e.strip())
    return res

def atraques_crucero(atraques:list[Atraque],
crucero: str,
clase: str|None = None,
fecha_inicio: date|None = None,
fecha_fin: date|None = None) -> list[tuple[str,date,int]]:
    lista = []
    for atraque in atraques:
        if ((fecha_inicio is None or fecha_inicio<atraque.fecha_atraque) and (fecha_fin is None or atraque.fecha_atraque<fecha_fin) and atraque.nombre_crucero == crucero):
            if (clase is None):
                tupla = (atraque.puerto_atraque, atraque.fecha_atraque, atraque.pasajeros_totales)
                lista.append(tupla)
            else:
                if clase not in atraque.pasajeros_por_clase:
                    tupla = (atraque.puerto_atraque, atraque.fecha_atraque, 0)
                    lista.append(tupla)
                else:    
                    tupla = (atraque.puerto_atraque, atraque.fecha_atraque, atraque.pasajeros_por_clase[clase])
                    lista.append(tupla)
    lista_ordenada = sorted(lista, key=lambda x:(x[0], x[1]))
    return lista_ordenada

def hay_conflicto_fechas_puerto(atraques: list[Atraque], puerto: str) -> bool:
    diccionario = dict()
    for atraque in atraques:
        if atraque.puerto_atraque == puerto:
            if atraque.fecha_atraque not in diccionario:
                diccionario[atraque.fecha_atraque] = 1
            else:
                diccionario[atraque.fecha_atraque] += 1
    for d in diccionario.values():
        if d>1:
            return True
    return False

def excursion_mas_popular(atraques:list[Atraque]) -> dict[str, str]:
    res = defaultdict(Counter)
    for atraque in atraques:
        res[atraque.puerto_atraque].update(atraque.excursiones)
    return {p: Counter(lst).most_common(1)[0][0] for p, lst in res.items()}

def crucero_menor_tiempo_retorno(atraques:list[Atraque], puerto: str) -> tuple[str,int] | None:
    diccionario = defaultdict(list)
    for atraque in atraques:
        if atraque.puerto_atraque == puerto:
            diccionario[atraque.nombre_crucero].append(atraque.fecha_atraque)
    con_retorno = {c: sorted(fechas) for c, fechas in diccionario.items() if len(fechas) >= 2}
    intervalos = []
    for c, fechas in con_retorno.items():
        minimo = min((f2 - f1).days for f1, f2 in zip(fechas, fechas[1:]))
        intervalos.append((c, minimo))
    if len(intervalos)==0:
        return None
    else:
        return min(intervalos, key=lambda t:t[1])