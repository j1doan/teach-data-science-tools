import time

for i in range(20):
    print(time.strftime("%H:%M:%S"), flush=True)
    if i < 19:
        time.sleep(30)
