# API REST: multiplicación de matrices

Proyecto de la Evaluación de Unidad II. Incluye FastAPI, autenticación JWT, PostgreSQL, validación Pydantic y pruebas HTTP.

## Usuarios de prueba

| Usuario | Contraseña |
|---|---|
| admin | Admin123* |
| estudiante | Estudiante123* |

Las contraseñas no se guardan en texto plano: `script.sql` contiene hashes PBKDF2.

## 1. Requisitos

- Python 3.11 o superior.
- PostgreSQL remoto (por ejemplo, Render PostgreSQL).
- Visual Studio Code (recomendado) con la extensión **REST Client**.

## 2. Preparar el proyecto en Windows

Abre la carpeta del proyecto en VS Code. En Terminal ejecuta:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Crea un archivo `.env` copiando `.env.example` y completa `DATABASE_URL` con la cadena de conexión de PostgreSQL y `SECRET_KEY` con una clave aleatoria larga. No publiques `.env`.

Para generar una clave segura puedes ejecutar:

```powershell
py -c "import secrets; print(secrets.token_urlsafe(48))"
```

## 3. Crear la base de datos

1. Crea una base de datos PostgreSQL en un proveedor remoto.
2. Copia la cadena de conexión interna/externa que el proveedor entrega.
3. Ejecuta el contenido de `script.sql` en la consola SQL de esa base de datos.
4. Verifica que exista la tabla `users` y los usuarios `admin` y `estudiante`.

## 4. Ejecutar la API localmente

En la terminal, con el entorno virtual activado:

```powershell
uvicorn app.main:app --reload
```

Abre `http://127.0.0.1:8000/docs`. También puedes usar `requests.http` con la extensión REST Client.

## 5. Probar los tres endpoints

1. En `requests.http`, deja `baseUrl` como `http://127.0.0.1:8000`.
2. Ejecuta la primera petición **Login**. Copia `access_token` de la respuesta.
3. Pega el token en la variable `@token` del archivo.
4. Ejecuta **Multiplicar matrices**. El resultado esperado es `[[58, 64], [139, 154]]`.
5. Ejecuta **Consultar usuario autenticado**. Debe devolver `id` y `username`, nunca el hash ni la contraseña.

También puedes repetir el login con `estudiante` / `Estudiante123*`.

## 6. Desplegar en Render

1. Sube la carpeta del proyecto a un repositorio GitHub.
2. En Render crea una cuenta e inicia sesión.
3. Selecciona **New + → Blueprint** y conecta el repositorio.
4. Render detectará `render.yaml` y propondrá un servicio web y una base PostgreSQL. Confirma la creación.
5. Espera a que el despliegue termine. Render asignará una URL pública, por ejemplo `https://nombre-del-servicio.onrender.com`.
6. Abre `https://TU-URL/health` y confirma que aparezca `{"status":"ok"}`.
7. Abre `https://TU-URL/docs` para probar la API.
8. En `requests.http`, cambia `baseUrl` por tu URL pública y repite login, multiplicación y consulta de usuario.
9. Si Render no ejecutó `script.sql` automáticamente, abre la consola de la base PostgreSQL y ejecuta ese archivo una sola vez. Si los usuarios ya existen, el script no los duplica.

**Importante:** la URL pública solo existe después de que tú crees/conectes el servicio en tu cuenta de Render. No puedo crear recursos en tu cuenta ni entregar una URL real sin acceso autorizado.

## Endpoints

| Método | Ruta | Seguridad |
|---|---|---|
| POST | `/login` | Pública |
| POST | `/multiplica` | Bearer token |
| GET | `/credenciales` | Bearer token |

## Códigos de respuesta principales

- `200`: operación correcta.
- `400`: dimensiones incompatibles para multiplicación.
- `401`: credenciales incorrectas o token inválido/expirado.
- `422`: JSON o matriz con estructura/tipos/dimensiones inválidas.

## Estructura

```text
api_multiplicacion_matrices/
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   └── matrices.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── security.py
├── .env.example
├── .gitignore
├── render.yaml
├── requests.http
├── requirements.txt
├── script.sql
└── README.md
```
