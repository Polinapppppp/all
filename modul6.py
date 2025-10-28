import time
from threading import Thread

start=time.time()
def get_thread(thread_name):
    time.sleep(1)
    print(thread_name)

for i in range(5):
    name=(f"Поток {i+1}")
    tread=Thread(target=get_thread,args=(name,))
    tread.start()
end=time.time()
par_time=end-start

start=time.time()
def get_thread(thread_name):
    time.sleep(1)
    print(thread_name)

for i in range(5):
    name = (f"Поток {i + 1}")
    get_thread(name)
end=time.time()
pos_time=end-start

print(f"разница {pos_time-par_time}")


import requests
def get_html(link):
    response=requests.get(link)
    return response.text

links=[
    'https://brunoyam.getcourse.ru/pl/teach/control/lesson/view?id=203321995',
    'https://twilight-lordfillm.ru/',
    'https://google.com',
    'https://yandex.ru',
]
start=time.time()
for url in links(4):
    tread=Thread(target=get_thread,args=(url,))
    tread.start()
end=time.time()
lin_pot=end-start

start=time.time()
for url in links(4):
    get_html(url)
end = time.time()
lin_pos=end-start
print(f"разница {lin_pos-lin_pot}")