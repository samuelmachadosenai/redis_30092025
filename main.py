import redis
import time
r = redis.Redis(host='10.1.68.172', port=6379, db=0)
r.ping()

# True

# ### Inserindo Dados ###

r.set('win', 'agua mode pedra dura')
# True

while(True):
    name = r.get('win')
    print(name.decode())
    time.sleep(1)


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
