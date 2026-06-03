# Máquina de Galton

## Descripción

Este es un archivo en Python que simula una **máquina de Galton** con **3000 canicas** y **12 niveles de obstáculos**. 

Una máquina de Galton es un dispositivo clásico que demuestra la distribución binomial y la curva de campana (distribución normal) mediante canicas que caen a través de una serie de obstáculos.

## Funcionalidad

El código contiene dos funciones principales:

1. **`simular_galton(n_canicas=3000, niveles=12)`**: 
   - Calcula dónde cae cada canica en los contenedores
   - Usa selección aleatoria para simular cada paso de la canica
   - Retorna un array con el número de canicas en cada contenedor

2. **`graficar_histograma(resultados)`**:
   - Dibuja un histograma con los resultados de la simulación
   - Visualiza la distribución de las canicas en forma de gráfica
   - Muestra el número de canicas en cada contenedor final

## Requisitos

- Python 3.x
- `matplotlib`: Para crear las gráficas
- `random`: Módulo estándar de Python (incluido por defecto)

## Instalación

```bash
pip install matplotlib
```

## Uso

Ejecuta el script directamente:

```bash
python galton.py
```

La simulación mostrará:
- Un mensaje indicando que está en proceso
- Los resultados numéricos por contenedor
- Una gráfica interactiva del histograma
