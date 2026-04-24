import threading
import time
import random

semaforo = threading.Semaphore(3)
en_uso = 0
mutex = threading.Lock()

def atleta(id):
    global en_uso

    print(f"Atleta {id} esperando")

    semaforo.acquire()

    with mutex:
        en_uso += 1
        print(f"Atleta {id} usando máquina | en uso: {en_uso}")

    time.sleep(random.uniform(0.5, 2))

    with mutex:
        en_uso -= 1
        print(f"Atleta {id} terminó | en uso: {en_uso}")

    semaforo.release()

hilos = []

for i in range(8):
    t = threading.Thread(target=atleta, args=(i,))
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()