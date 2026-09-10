import threading
def task():
    print("Python thread is running")

t1 = threading.Thread(target=task)

t1.start()