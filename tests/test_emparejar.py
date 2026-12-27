from datetime import date

from red_solidaria.emparejar import puntuar, sugerir
from red_solidaria.zonas import ZONAS, distancia_km

HOY = date(2026, 12, 27)


def oferta(**kw):
    base = {"id": 1, "categoria": "alimentos", "cantidad": 10, "zona": "La Mariscal", "caduca": None, "estado": "disponible"}
    return {**base, **kw}


def necesidad(**kw):
    base = {"id": 1, "categoria": "alimentos", "cantidad": 10, "zona": "La Mariscal", "urgencia": "media", "estado": "abierta"}
    return {**base, **kw}


def test_distancias():
    assert distancia_km("La Mariscal", "La Mariscal") == 0
    assert 0 < distancia_km("La Mariscal", "Manuela Sáenz (Centro)") < 5
    assert distancia_km("Calderón", "Quitumbe") > 20
    for a in ZONAS:
        for b in ZONAS:
            assert abs(distancia_km(a, b) - distancia_km(b, a)) < 1e-9


def test_categoria_distinta_no_empareja():
    assert puntuar(oferta(categoria="ropa"), necesidad(), HOY) is None


def test_caducada_o_reservada_no_empareja():
    assert puntuar(oferta(caduca="2026-12-26"), necesidad(), HOY) is None
    assert puntuar(oferta(estado="reservada"), necesidad(), HOY) is None
    assert puntuar(oferta(), necesidad(estado="cubierta"), HOY) is None


def test_mas_cerca_gana():
    cerca = puntuar(oferta(zona="La Mariscal"), necesidad(), HOY)
    lejos = puntuar(oferta(zona="Quitumbe"), necesidad(), HOY)
    assert cerca.puntaje > lejos.puntaje
    assert "Misma zona" in cerca.motivos


def test_urgencia_y_caducidad_suben_el_puntaje():
    normal = puntuar(oferta(), necesidad(), HOY)
    assert puntuar(oferta(), necesidad(urgencia="alta"), HOY).puntaje > normal.puntaje
    pronto = puntuar(oferta(caduca="2026-12-28"), necesidad(), HOY)
    assert pronto.puntaje > normal.puntaje
    assert any("Caduca pronto" in m for m in pronto.motivos)


def test_cobertura_parcial():
    s = puntuar(oferta(cantidad=5), necesidad(cantidad=20), HOY)
    assert "Cubre el 25% de lo pedido" in s.motivos


def test_sugerir_ordena_y_limita():
    ofertas = [oferta(id=1, zona="Quitumbe"), oferta(id=2), oferta(id=3, categoria="ropa")]
    resultado = sugerir(ofertas, [necesidad()], HOY)
    assert [s.oferta_id for s in resultado] == [2, 1]
    assert len(sugerir(ofertas * 10, [necesidad()], HOY, limite=3)) == 3
