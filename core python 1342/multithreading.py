#multithreading
import time
def task1():
    for i in range(5):
        print("task1:",i)
        time.sleep(1)
def task2():
    for i in range(5):
        print("task2:",i)
        time.sleep(1)

t1=task1()
t2=task2()  

import threading
import time
class demo:
    def m1(self):
        for i in range(9):
            print("task1:",i)
            time.sleep(0.5)

    def m2(self):
        for i in range(4):
            print("task2:",i)
            time.sleep(0.5)
    def main(self):
        print('task completed')        

d=demo()
t1=threading.Thread(target=d.m1)
t2=threading.Thread(target=d.m2)
t1.start()
t2.start()
d.main()

