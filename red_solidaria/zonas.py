"""Zonas de Quito (administraciones zonales del Distrito Metropolitano).

Las coordenadas son el centro aproximado de cada zona. Sirven para estimar la cercanía entre
quien dona y quien recibe, no para ubicar a nadie.
"""

from math import asin, cos, radians, sin, sqrt

ZONAS: dict[str, tuple[float, float]] = {
    "Calderón": (-0.098, -78.423),
    "La Delicia": (-0.110, -78.495),
    "Eugenio Espejo (Norte)": (-0.165, -78.480),
    "La Mariscal": (-0.203, -78.490),
    "Manuela Sáenz (Centro)": (-0.220, -78.512),
    "Eloy Alfaro (Sur)": (-0.245, -78.523),
    "Quitumbe": (-0.300, -78.555),
    "Los Chillos": (-0.300, -78.450),
    "Tumbaco": (-0.212, -78.400),
}

CATEGORIAS = {
    "alimentos": "Alimentos",
    "ropa": "Ropa y calzado",
    "muebles": "Muebles y enseres",
    "higiene": "Higiene y limpieza",
    "salud": "Salud (medicinas sin receta, insumos)",
    "educacion": "Educación (útiles, libros, tutorías)",
    "empleo": "Empleo y capacitación",
    "vivienda": "Vivienda y abrigo (cobijas, colchones)",
    "otro": "Otro",
}

URGENCIAS = {"alta": "Alta", "media": "Media", "baja": "Baja"}

TIPOS_ORGANIZACION = {
    "fundacion": "Fundación u ONG",
    "comedor": "Comedor comunitario",
    "albergue": "Albergue o casa de acogida",
    "barrial": "Organización barrial",
    "escuela": "Escuela o centro educativo",
    "gad": "Gobierno local (GAD)",
    "otra": "Otra",
}


def distancia_km(zona_a: str, zona_b: str) -> float:
    """Distancia aproximada en kilómetros entre los centros de dos zonas (fórmula de Haversine)."""
    if zona_a == zona_b:
        return 0.0
    (lat1, lon1), (lat2, lon2) = ZONAS[zona_a], ZONAS[zona_b]
    dlat, dlon = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    return 2 * 6371 * asin(sqrt(a))
