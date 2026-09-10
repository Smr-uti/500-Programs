import threading

def task1():
    print("Thread 1 is running")

def task2():
    print("Thread 2 is running")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()