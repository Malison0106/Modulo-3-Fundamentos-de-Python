import random
import matplotlib.pyplot as plt

# Función que simula la caída de las canicas
def simular_galton(n_canicas=3000, niveles=12):
    # Creo una lista con un contenedor por cada posible posición final
    contenedores = [0] * (niveles + 1)
    for i in range(n_canicas):
        pos = 0
        # Cada nivel la canica decide ir a la izquierda (0) o derecha (1)
        for j in range(niveles):
            paso = random.choice([0, 1])  # decisión simple como lo haría un estudiante
            pos += paso
        contenedores[pos] += 1
    return contenedores

# Función que grafica el histograma con etiquetas y título
def graficar_histograma(resultados):
    indices = list(range(len(resultados)))
    plt.figure(figsize=(10, 6))
    plt.bar(indices, resultados, color='lightgreen', edgecolor='black')
    plt.title('Máquina de Galton - 3000 canicas, 12 niveles')
    plt.xlabel('Contenedor (posición final)')
    plt.ylabel('Número de canicas')
    plt.xticks(indices)  # mostrar cada contenedor en el eje x
    plt.grid(axis='y', linestyle='--', alpha=0.4)
    plt.tight_layout()
    plt.show()

# Bloque principal que ejecuta la simulación y muestra la gráfica
if __name__ == "__main__":
    print("Iniciando simulación... (esto puede tardar unos segundos)")
    resultados = simular_galton()  # usa los valores por defecto: 3000 canicas, 12 niveles
    print("Simulación terminada. Resultados por contenedor:")
    print(resultados)
    graficar_histograma(resultados)
