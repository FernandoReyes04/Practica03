# Práctica03 — Entorno virtual y dependencias

Este README contiene los comandos para crear un entorno virtual en Python y para instalar las dependencias dentro de él. Las instrucciones están orientadas a Windows PowerShell (pwsh), con alternativas breves para CMD y bash (Linux/macOS).

## 1) Crear el entorno virtual (PowerShell)
Abre una terminal PowerShell en la carpeta del proyecto y ejecuta:

## 2) Crear el entorno virtual (directorio oculto .venv recomendado)
python -m venv .venv

## 3) Activar el entorno en PowerShell
.\.venv\Scripts\Activate.ps1

## 4) Comandos para el entorno virtual

pip install pytest coverage pytest-cov

## 5) Comandos para generar reporte HTML

coverage run -m pytest test_validador.py -v

coverage html
