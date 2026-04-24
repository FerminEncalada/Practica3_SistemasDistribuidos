import threading
import time
import random

def run_rw():

    lectores=0

    mutex=threading.Lock()

    writer_lock=threading.Semaphore(1)

    log=[]

    def lector(i):
        nonlocal lectores

        with mutex:
            lectores+=1

            if lectores==1:
                writer_lock.acquire()

        log.append(
          f"Lector {i} leyendo"
        )

        time.sleep(
          random.uniform(.2,.8)
        )

        with mutex:
            lectores-=1

            if lectores==0:
                writer_lock.release()


    def escritor(i):

        writer_lock.acquire()

        log.append(
         f"Escritor {i} escribiendo"
        )

        time.sleep(.8)

        writer_lock.release()


    threads=[]

    for i in range(5):
        threads.append(
          threading.Thread(
             target=lector,
             args=(i,)
          )
        )

    for i in range(2):
        threads.append(
         threading.Thread(
            target=escritor,
            args=(i,)
         )
        )

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    return{
      "resultado":
      "lectores concurrentes y escritor exclusivo",
      "log":log
    }