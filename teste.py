import redis
r = redis.Redis(host='10.1.69.134', port=6379, db=0)
print(r.ping())