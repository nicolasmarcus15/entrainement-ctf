from pathlib import Path

FILES = Path(__file__).parent / "files"

def f_inversed(a, b, y, n):
    return (pow(a, -1, n)*(y-b))%n

charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_-!"

encrypted = "-4-c57T5fUq9UdO0lOqiMqS4Hy0lqM4ekq-0vqwiNoqzUq5O9tyYoUq2_"

def decrypt(message, a, b, n):
    decrypted = ""
    for char in message:
        x = charset.index(char)
        x = f_inversed(a,b,x, n)
        decrypted += charset[x]
    
    return decrypted

n = len(charset)

for a in range(2,n):
    for b in range(1,n):
        texte = decrypt(encrypted, a, b, n)
        if texte.startswith("404CTF{"):
            print(a, b, texte)
