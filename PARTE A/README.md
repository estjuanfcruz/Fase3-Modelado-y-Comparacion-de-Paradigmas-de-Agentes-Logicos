# Agente Basado en Conocimiento (KB-Agent) - Parte A (Despliegue Seguro en Cloud)

Este repositorio contiene la implementación en Python de un Agente Basado en Conocimiento (KB-Agent) con arquitectura declarativa (Base de Conocimiento y Motor de Inferencia) y ciclo TELL-ASK, aplicado al sistema de autorización y despliegue seguro de microservicios en infraestructura crítica cloud.

## Integrantes

Jamilton Estid Preciado Mosquera | est.jamilton.preci@unimilitar.edu.co | 200605

Juan Felipe Cruz Triana | est.juanf.cruz@unimilitar.edu.co | 200584

## Estructura del Código
- `agente_despliegue_cloud.py`: Contiene la arquitectura declarativa del agente (`ReglaConocimiento`, `BaseDeConocimiento` y `AgenteBasadoEnConocimiento`), las reglas de seguridad cloud y la ejecución de inferencia mediante Modus Ponens en los instantes t=0 y t=1.

## Cómo ejecutar
Para ejecutar la simulación y visualizar la traza de inferencia TELL-ASK, corre el siguiente comando en la terminal:

```bash
python agente_despliegue_cloud.py
```