import threading
import time

# =========================
# CONFIGURACIÓN
# =========================
N_HILOS = 5
M_VENTAS = 1000000

# =========================
# SECUENCIAL
# =========================
def secuencial():
    contador = 0
    for _ in range(N_HILOS * M_VENTAS):
        contador += 1
    return contador

# =========================
# CONCURRENTE (CON MUTEX)
# =========================
contador_concurrente = 0
mutex = threading.Lock()

def vender():
    global contador_concurrente
    for _ in range(M_VENTAS):
        with mutex:
            contador_concurrente += 1

def concurrente():
    global contador_concurrente
    contador_concurrente = 0

    hilos = []
    for _ in range(N_HILOS):
        t = threading.Thread(target=vender)
        hilos.append(t)
        t.start()

    for t in hilos:
        t.join()

    return contador_concurrente

# =========================
# MEDICIÓN DE TIEMPOS
# =========================

# Secuencial
inicio = time.time()
res1 = secuencial()
fin = time.time()
tiempo_secuencial = fin - inicio

# Concurrente
inicio = time.time()
res2 = concurrente()
fin = time.time()
tiempo_concurrente = fin - inicio

# =========================
# RESULTADOS
# =========================
print("\n===== RESULTADOS =====")
print("Secuencial:", res1, "| Tiempo:", tiempo_secuencial)
print("Concurrente:", res2, "| Tiempo:", tiempo_concurrente)

if res1 == res2:
    print("Ambos resultados son correctos")
else:
    print("Error en resultados")

print("\nComparación:")
if tiempo_concurrente < tiempo_secuencial:
    print("Concurrente más rápido")
else:
    print("Secuencial más rápido")

