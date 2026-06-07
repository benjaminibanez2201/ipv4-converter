# Conversor IPv4

Aplicacion de escritorio en Python con Tkinter para convertir direcciones IPv4 entre formato decimal y binario.

## Requisitos

- Windows
- Python 3.12 o superior
- PyInstaller para generar el ejecutable

## Instalacion

Instala PyInstaller con:

```powershell
python -m pip install pyinstaller
```

## Ejecucion desde codigo fuente

Ejecuta la aplicacion con:

```powershell
python app.py
```

## Generar ejecutable Windows

Desde la raiz del proyecto, ejecuta:

```powershell
pyinstaller --onefile --windowed app.py
```

Tambien puedes usar el script auxiliar:

```powershell
.\build.ps1
```

El ejecutable se genera en:

```text
dist\app.exe
```

## Ejecutar el .exe

Despues de compilar, abre:

```powershell
.\dist\app.exe
```

El ejecutable inicia directamente la interfaz grafica, sin ventana de consola.
