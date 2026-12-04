# Hola Django

Aplicación web mínima desarrollada con Django que responde con un saludo de bienvenida en la ruta principal.

## Tecnologías

- Python
- Django 6.1
- SQLite
- python-dotenv
- Entorno virtual de Python

## Funcionamiento

El proyecto expone dos rutas:

| Ruta | Vista | Descripción |
| --- | --- | --- |
| `/` | `saludo.views.saludo` | Devuelve una página HTML con el mensaje de saludo |
| `/admin/` | Django Admin | Interfaz administrativa incluida con Django |

La configuración principal se encuentra en `hola/settings.py`. Las rutas de la aplicación se combinan desde `hola/urls.py` con las rutas definidas en `saludo/urls.py`.

## Requisitos

- Python 3.15 o una versión compatible con Django 6.1
- `pip`
- Git opcional para clonar el repositorio

## Instalación

### 1. Obtener el proyecto

```powershell
git clone https://github.com/gzdariof/django_saludo.git
cd django_saludo
```

Si ya descargaste el proyecto, abre una terminal en la carpeta que contiene `manage.py`.

### 2. Crear y activar un entorno virtual

En Windows PowerShell:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

En Windows Command Prompt:

```bat
py -m venv venv
venv\Scripts\activate.bat
```

En Linux o macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar las dependencias

```powershell
python -m pip install --upgrade pip
python -m pip install "Django>=6.1,<6.2" python-dotenv
```

> El proyecto no incluye actualmente un archivo de dependencias como `requirements.txt`. Los paquetes anteriores son los necesarios por la configuración actual.

### 4. Configurar las variables de entorno

Copia el archivo de ejemplo:

```powershell
Copy-Item .env.example .env
```

En Linux o macOS:

```bash
cp .env.example .env
```

Ejemplo de `.env`:

```dotenv
SECRET_KEY=generar_una_clave_segura
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

`SECRET_KEY`, `DEBUG` y `ALLOWED_HOSTS` se leen desde el entorno mediante `python-dotenv`. En producción, `DEBUG` debe ser `False`, `SECRET_KEY` debe mantenerse privada y `ALLOWED_HOSTS` debe incluir únicamente los dominios permitidos.

## Base de datos

La aplicación usa SQLite y el archivo `db.sqlite3` de la raíz del proyecto.

Antes de iniciar por primera vez, aplica las migraciones:

```powershell
python manage.py migrate
```

Para crear un usuario administrativo:

```powershell
python manage.py createsuperuser
```

## Ejecutar el servidor

```powershell
python manage.py runserver
```

Abre en el navegador:

- Aplicación: http://127.0.0.1:8000/
- Panel administrativo: http://127.0.0.1:8000/admin/

## Pruebas

Ejecuta la suite de pruebas de Django:

```powershell
python manage.py test
```

También puedes ejecutar comprobaciones del proyecto:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
```

## Estructura del proyecto

```text
hola_django/
├── hola/
│   ├── settings.py       # Configuración del proyecto
│   ├── urls.py           # Enrutamiento principal
│   ├── asgi.py           # Entrada ASGI
│   └── wsgi.py           # Entrada WSGI
├── saludo/
│   ├── views.py          # Vista del saludo
│   ├── urls.py           # Rutas de la aplicación
│   ├── models.py         # Modelos de datos
│   ├── tests.py          # Pruebas de la aplicación
│   └── migrations/       # Migraciones
├── db.sqlite3            # Base de datos SQLite
├── .env.example          # Ejemplo de variables de entorno
└── manage.py             # CLI administrativa de Django
```

## Notas de configuración

- El idioma configurado es `en-us`.
- La zona horaria configurada es UTC.
- Los archivos estáticos se sirven desde la ruta `/static/`.
- El backend de correo configurado escribe los mensajes en la consola.
