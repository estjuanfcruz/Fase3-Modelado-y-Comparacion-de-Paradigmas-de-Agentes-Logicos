# Agente Inteligente Organizador de Archivos - Parte B (Agente Basado en Conocimiento)

Este repositorio contiene la implementación en Python de un Agente Basado en Conocimiento (KB-Agent) con arquitectura declarativa y motor de inferencia por encadenamiento hacia adelante (Modus Ponens), aplicado a la gestión segura y limpieza automatizada del directorio de descargas.

## Integrantes

Jamilton Estid Preciado Mosquera | est.jamilton.preci@unimilitar.edu.co | 200605

Juan Felipe Cruz Triana | est.juanf.cruz@unimilitar.edu.co | 200584

## Estructura del Código
- `agente_organizador_kb.py`: Contiene las clases modulares del agente (`ReglaConocimiento`, `BaseDeConocimiento` y `AgenteBasadoEnConocimiento`), las proposiciones y reglas normativas del organizador de archivos y la simulación de perceptos en los instantes t=0 y t=1.

## Cómo ejecutar
Para ejecutar la simulación y visualizar la traza de inferencia TELL-ASK, corre el siguiente comando en la terminal:

```bash
python agente_organizador_kb.py
```