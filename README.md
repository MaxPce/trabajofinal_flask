# Calculadora de Seguros por Edad

Aplicación web en **Flask** que estima el costo de un seguro según la edad del usuario.  
Utiliza un modelo de Machine Learning previamente entrenado y escaladores guardados con `joblib`.

## Requisitos

- Python 3.x
- Flask
- joblib
- numpy
- scikit-learn

## Instalación

1. Clonar este repositorio:

```bash
git clone https://github.com/MaxPce/trabajofinal_flask.git
cd TU_REPOSITORIO
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Uso

1. Ejecutar la aplicación:

```bash
python app.py
```

2. Abrir en el navegador:

```
http://127.0.0.1:5000
```

## Archivos principales

- **app.py** → Aplicación Flask.
- **ml_test.py** → Prueba del modelo en consola.
- **/templates/index.html** → Interfaz web.
- **/model/** → Archivos del modelo y escaladores.

## Autor

Tu Nombre - 2025
