# Red Solidaria Quito

Una aplicación web que conecta lo que a alguien le sobra con lo que a una organización le falta.
Restaurantes, empresas, tiendas y vecinos publican lo que pueden donar; fundaciones, comedores,
albergues y organizaciones barriales verificadas publican lo que necesitan. La aplicación sugiere
quién puede ayudar a quién según la categoría, la cercanía, la urgencia y la fecha de caducidad.

Responde al problema
["Falta una red solidaria que conecte recursos disponibles con niños, familias vulnerables y personas sin hogar"](https://soluciones.redplanettribe.org/problemas/14-falta-una-red-solidaria-que-conecte-recursos-disponibles-con)
publicado en [soluciones.redplanettribe.org](https://soluciones.redplanettribe.org).

## Qué hace

- **Donaciones**: quien dona publica qué tiene, cuánto, en qué zona de Quito y hasta cuándo sirve
  (importante para alimentos).
- **Necesidades**: las organizaciones publican lo que necesitan y qué tan urgente es.
- **Sugerencias**: para cada necesidad, la aplicación ordena las donaciones que sirven, con un
  puntaje y sus motivos ("a unos 6 km", "necesidad urgente", "caduca pronto").
- **Reservas y entregas**: la organización reserva una donación; solo entonces cada parte ve el
  correo de la otra para coordinar. Quien dona marca la entrega y la página de inicio muestra el
  impacto por categoría.
- **Por rescatar**: la página de inicio muestra los alimentos que caducan hoy o mañana y a qué
  organización le servirían más, para que no se desperdicien.
- **Compartir por WhatsApp**: cada donación y cada necesidad tiene un botón que abre WhatsApp con el
  mensaje listo para el grupo del barrio o de la fundación, sin cuentas ni APIs.
- **API abierta**: `/api/ofertas` y `/api/necesidades` devuelven en JSON lo que está disponible, sin
  correos ni datos de contacto, para que otras apps, bots o mapas lo muestren.
- **Verificación**: una cuenta de administración confirma que cada organización existe antes de
  que pueda publicar necesidades o reservar.

### Privacidad desde el diseño

Las personas que reciben la ayuda **no tienen cuenta ni aparecen en la aplicación**: solo trabajan
las organizaciones que las atienden. Así no se exponen datos de familias, niñas, niños ni
personas sin hogar. Además:

- Las contraseñas se guardan con hash, los formularios tienen protección CSRF y las cookies de
  sesión son `HttpOnly`.
- El correo de cada cuenta solo se muestra a la otra parte de una reserva.
- Cada persona puede descargar sus datos en JSON y eliminar su cuenta desde su panel (derechos de
  acceso, portabilidad y eliminación de la LOPDP).
- Incluye una plantilla de política de privacidad en `/privacidad`, que quien instale la
  aplicación debe completar.

## Cómo correrla en tu computadora

Necesitas Python 3.10 o más nuevo.

```sh
git clone https://github.com/juanmasvc-source/red-solidaria
cd red-solidaria
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app red_solidaria datos-demo      # opcional: datos inventados para probar
flask --app red_solidaria run --debug
```

Abre http://127.0.0.1:5000. Con los datos de ejemplo puedes entrar como:

| Correo | Rol |
|---|---|
| `panaderia@demo.test` | Donante |
| `albergue@demo.test` | Organización verificada (mira "Sugerencias") |
| `fundacion@demo.test` | Organización sin verificar |
| `admin@demo.test` | Administración |

La contraseña de todas es `demo12345`.

Para crear la primera cuenta de administración de verdad:

```sh
flask --app red_solidaria crear-admin
```

## Pruebas

```sh
pip install -r requirements-dev.txt
pytest
```

Las pruebas cubren el emparejamiento, el flujo completo (publicar, sugerir, reservar, entregar),
que dos organizaciones no reserven lo mismo, el rescate de comida, WhatsApp, la API pública, permisos, validaciones, CSRF, escape de HTML,
redirecciones y los derechos de acceso y eliminación.

## Ponerla en internet

La aplicación guarda todo en un archivo SQLite, así que no necesita una base de datos aparte.
Para publicarla hace falta un servicio de hosting que dé **un disco persistente** (por ejemplo,
un servidor pequeño, Fly.io o Railway con volumen). Hay un `Dockerfile` listo:

```sh
docker build -t red-solidaria .
docker run -p 8000:8000 -v red-solidaria-datos:/datos red-solidaria
```

Variables de entorno:

| Variable | Para qué |
|---|---|
| `RED_SOLIDARIA_BD` | Ruta del archivo SQLite. |
| `RED_SOLIDARIA_CLAVE_SECRETA` | Clave que firma las sesiones. Si no la pones, se crea una y se guarda en la carpeta `instance/`. |
| `RED_SOLIDARIA_HTTPS` | `1` para que la cookie de sesión solo viaje por HTTPS (el `Dockerfile` ya lo pone). |

Antes de abrirla al público: completa la política de privacidad con los datos de quien la
administra y define cómo vas a verificar a las organizaciones.

## Límites y próximos pasos

- La cercanía usa el centro aproximado de las 9 administraciones zonales de Quito
  (`red_solidaria/zonas.py`), no direcciones exactas. Agregar parroquias u otras ciudades es
  agregar filas a esa lista.
- No envía correos ni notificaciones: cada parte revisa su panel. Un siguiente paso sería avisar
  por correo o WhatsApp cuando haya una sugerencia o una reserva.
- La verificación de organizaciones es manual.
- SQLite funciona bien para una ciudad; con mucho tráfico convendría PostgreSQL.

## Licencia

[MIT](LICENSE).
