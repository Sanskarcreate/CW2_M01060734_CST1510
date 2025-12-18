import bcrypt

def generate_hash(psw):
    byte_psw = psw.encode('utf-8')
    salt = bcrypt.gensalt()                  # generate a proper salt
    hash = bcrypt.hashpw(byte_psw, salt)    # pass both password and salt
    return hash.decode('utf-8')              # optional: decode for storage

def valid_hash(psw, hash):
    hash = hash.encode('utf-8')             # encode stored hash back to bytes
    byte_psw = psw.encode('utf-8')
    is_valid = bcrypt.checkpw(byte_psw, hash)
    return is_valid
