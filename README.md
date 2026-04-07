# Paquete Básico de Encriptación - Evaluación Semana 4
**Estudiante:** David  
**Carrera:** Ingeniería en Informática - Duoc UC  

## Descripción
Este programa es una herramienta de línea de comandos (CLI) desarrollada en Python para el cifrado y descifrado de archivos de texto plano utilizando el estándar **AES**.

## Especificaciones Técnicas
* **Algoritmo:** AES (Advanced Encryption Standard).
* **Modo de Operación:** **ECB (Electronic Codebook)**. Se seleccionó este modo por su claridad para demostrar el cifrado por bloques en un entorno educativo.
* **Tamaño de Llave:** 128 bits (16 bytes).
* **Relleno (Padding):** PKCS7, utilizado para asegurar que el archivo de entrada cumpla con el tamaño de bloque requerido por AES (múltiplos de 16 bytes).

## Estructura del Proyecto
* `entrega2.py`: Programa principal con lógica de cifrado/descifrado.
* `requirements.txt`: Dependencias del proyecto.
* `mensaje_prueba.txt`: Archivo de texto para pruebas (< 1 KB).
* `key.bin`: Archivo generado automáticamente que contiene la llave simétrica.
* `capturas/`: Evidencia de ejecución.

## Instrucciones de Uso
1. Instalar dependencias:
   ```bash pip install -r requirements.txt