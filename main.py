import redis
import time
r = redis.Redis(host='10.1.69.134', port=6379, db=0)
r.ping()

# True

# ["👊", "", "✌"
r.hset("669", "p1", "abobora")
# r.hset("8888", "p2", "")

while(True):
    dados = r.hgetall("669")
    p1 = dados["p1".encode()].decode()
    p2 = dados["p2".encode()].decode()
    if p1 != "" and p2 != "":
        print(p1, p2)
        exit()













# ### Inserindo Dados ###

# r.set('win', '')
# # True:

# while(True):
#     name = r.get('win')
#     print(name.decode())
#     time.sleep(1)


# r.delete('samuel_mykey') 
# #### Obtendo Dados ###

# name = r.get('samuel_mykey')
# print(name.decode())
# # myvalue



# ### Removendo Dados ###

# >>> r.delete('_mykey')
# 1
# >>> name = r.get('_mykey')
# >>> print(name.decode())
# Traceback (most recent call last):
# File "", line 1, in print(name.decode())
# ^^^^^^^^^^^
# AttributeError: 'NoneType' object has no attribute 'decode'
