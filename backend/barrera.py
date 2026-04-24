import threading
import time
import random

N_TOTAL = 5
contador = 0

mutex = threading.Lock()
condicion = threading.Condition(mutex)

def hilo(id):
    global contador

    print(f"Hilo {id} en Fase 1")
    time.sleep(random.uniform(0.5, 2))

    with condicion:
        contador += 1
        print(f"Hilo {id} llegó a la barrera ({contador})")

        if contador == N_TOTAL:
            condicion.notify_all()
        else:
            while contador < N_TOTAL:
                condicion.wait()

    print(f"Hilo {id} pasa a Fase 2")

hilos = []

for i in range(N_TOTAL):
    t = threading.Thread(target=hilo, args=(i,))
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()
    