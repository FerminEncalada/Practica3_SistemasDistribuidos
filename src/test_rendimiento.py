import time

def secuencial():
    total = 0
    for _ in range(5000000):
        total += 1
    return total

inicio = time.time()
secuencial()
fin = time.time()

print("Tiempo secuencial:", fin - inicio)