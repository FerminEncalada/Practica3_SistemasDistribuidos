import threading

boletos_vendidos = 0
mutex = threading.Lock()

N_HILOS = 5
M_VENTAS = 1000000

def vender():
    global boletos_vendidos
    for _ in range(M_VENTAS):
        with mutex:
            boletos_vendidos += 1

hilos = []

for _ in range(N_HILOS):
    t = threading.Thread(target=vender)
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()

print("Ventas Totales:", boletos_vendidos)
print("Esperado:", N_HILOS * M_VENTAS)

