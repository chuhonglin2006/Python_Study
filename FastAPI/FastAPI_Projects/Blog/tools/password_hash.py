"""
密码加密,密码对比
"""
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=['bcrypt'],deprecated='auto')

'''密码加密'''
def password_encryption(password:str):
    return pwd_context.hash(password)


'''密码对比'''
def check_password(password:str,hash_password:str):
    return pwd_context.verify(password,hash_password)