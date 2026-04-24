import threading
import time
import random

buffer = []
BUFFER_SIZE = 10

mutex = threading.Lock()
espacios_vacios = threading.Semaphore(BUFFER_SIZE)
productos = threading.Semaphore(0)

TOTAL_ITEMS = 20

def productor():
    for i in range(TOTAL_ITEMS):
        item = f"Pan {i}"

        espacios_vacios.acquire()
        with mutex:
            buffer.append(item)
            print(f"Produjo: {item} | buffer: {len(buffer)}")

        productos.release()
        time.sleep(random.uniform(0.1, 0.5))

def consumidor():
    for _ in range(TOTAL_ITEMS):
        productos.acquire()
        with mutex:
            item = buffer.pop(0)
            print(f"Consumió: {item} | buffer: {len(buffer)}")

        espacios_vacios.release()
        time.sleep(random.uniform(0.2, 0.6))

p = threading.Thread(target=productor)
c = threading.Thread(target=consumidor)

p.start()
c.start()

p.join()
c.join()
