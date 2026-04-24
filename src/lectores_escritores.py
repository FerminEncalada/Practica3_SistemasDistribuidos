import threading
import time
import random

lectores = 0
mutex_lectores = threading.Lock()
sem_escritor = threading.Semaphore(1)

def lector(id):
    global lectores

    with mutex_lectores:
        lectores += 1
        if lectores == 1:
            sem_escritor.acquire()

    print(f"Lector {id} leyendo")
    time.sleep(random.uniform(0.5, 1.5))

    with mutex_lectores:
        lectores -= 1
        if lectores == 0:
            sem_escritor.release()

    print(f"Lector {id} terminó")

def escritor(id):
    sem_escritor.acquire()

    print(f"Escritor {id} escribiendo")
    time.sleep(random.uniform(1, 2))

    print(f"Escritor {id} terminó")

    sem_escritor.release()

hilos = []

# Lectores
for i in range(5):
    t = threading.Thread(target=lector, args=(i,))
    hilos.append(t)

# Escritores
for i in range(2):
    t = threading.Thread(target=escritor, args=(i,))
    hilos.append(t)

for t in hilos:
    t.start()

for t in hilos:
    t.join()

    