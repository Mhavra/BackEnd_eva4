# BackEnd_eva4

API backend para la gestión de eventos, desarrollada con Django y Django REST Framework.

## Descargar el proyecto

Con Git:

```bash
git clone https://github.com/Mhavra/BackEnd_eva4
```

También puedes descargar el proyecto como ZIP, descomprimirlo y abrir una terminal dentro de la carpeta que contiene `manage.py`.

## Instalar dependencias

Crea y activa un entorno virtual.

**PowerShell:**

```powershell
py -m venv env
.\env\Scripts\Activate.ps1
```

**CMD:**

```bat
py -m venv env
env\Scripts\activate.bat
```

Instala las dependencias definidas en `requirements.txt`:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Preparar la base de datos

Ejecuta las migraciones de Django:

```bash
python manage.py migrate
```

La configuración incluida utiliza SQLite (`db.sqlite3`). Para crear un usuario administrador y acceder al panel de administración, ejecuta:

```bash
python manage.py createsuperuser
```

## Ejecutar el servidor

```bash
python manage.py runserver
```

Visita `http://127.0.0.1:8000/` en el navegador. Detén el servidor con `Ctrl+C`.

## Comandos útiles

Verificar la configuración:

```bash
python manage.py check
```

Si cambias los modelos, genera y aplica las migraciones:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Estructura principal

- `manage.py`: comandos de administración de Django.
- `backend_naya/`: configuración y rutas principales.
- `eventos/`: aplicación con modelos, serializadores, vistas y rutas de eventos.
- `requirements.txt`: dependencias de Python.
- `db.sqlite3`: base de datos SQLite incluida.

## Declaracion de uso de la IA

Usé Deepseek para generar la estructura base de la estructura, los serializadores y vistas, otras partes tambien, este readme y para depurar los errores del diagnóstico que tenia 14/100 despues estaba peor, despues mejoro, y era el serializer el error, y tambien en la capa 8. Revisé y ajusté manualmente: el campo descripcion sin tilde, el pagination_class = None en categorías/etiquetas, y el manejo de DjangoValidationError en el registro.