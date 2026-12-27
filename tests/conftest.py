import re

import pytest

from red_solidaria import create_app, db


@pytest.fixture
def app(tmp_path):
    app = create_app({"TESTING": True, "SECRET_KEY": "pruebas", "BASE_DE_DATOS": str(tmp_path / "prueba.sqlite")})
    yield app


@pytest.fixture
def cliente(app):
    return app.test_client()


def token(cliente) -> str:
    html = cliente.get("/entrar").get_data(as_text=True)
    return re.search(r'name="csrf" value="([^"]+)"', html).group(1)


class Navegador:
    """Un cliente con sesión propia, que agrega el token CSRF a cada formulario."""

    def __init__(self, app):
        self.c = app.test_client()

    def get(self, url, **kw):
        return self.c.get(url, **kw)

    def post(self, url, datos=None, **kw):
        datos = dict(datos or {})
        datos.setdefault("csrf", token(self.c))
        return self.c.post(url, data=datos, **kw)

    def registrar(self, correo, rol="donante", zona="La Mariscal", tipo="comedor", nombre=None):
        return self.post("/registro", {
            "rol": rol, "nombre": nombre or correo.split("@")[0], "correo": correo, "clave": "clave-segura",
            "zona": zona, "tipo_organizacion": tipo, "acepto": "si",
        })

    def entrar(self, correo, clave="clave-segura"):
        return self.post("/entrar", {"correo": correo, "clave": clave})


@pytest.fixture
def navegador(app):
    return lambda: Navegador(app)


@pytest.fixture
def verificar(app):
    def _verificar(correo):
        with app.app_context():
            con = db.conectar()
            con.execute("UPDATE usuarios SET verificada = 1 WHERE correo = ?", (correo,))
            con.commit()

    return _verificar
