import random

"""
默认的 random 模块生成的伪随机数不适合用于密码学，因为其算法是可预测的。
对于需要高安全性的场景（如生成密码、令牌、密钥），应使用 SystemRandom类，
它利用操作系统提供的安全随机源（如 /dev/urandom 或 CryptGenRandom）生成随机数。
"""


# 创建安全随机数生成器
safe_random = random.SystemRandom()

# 生成安全的随机数
print(safe_random.randint(100000,999999))

# 生成安全的随机字符串
import string
chars = string.ascii_letters + string.digits + string.punctuation
password = ''.join(safe_random.choice(chars) for index in range(16))
print(password)