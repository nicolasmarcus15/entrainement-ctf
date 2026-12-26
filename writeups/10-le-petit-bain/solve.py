encrypted = "C_ef8K8rT83JC8I0fOPiN6P!liE03W2NXFh1viJCROAqXb6o"

charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_-!"
n = len(charset)

debut = "404CTF{tHe_c"
deb_clair = [charset.index(c) for c in debut]
deb_chiffre = [charset.index(c) for c in encrypted[:12]]


def f_inversed(a, b, n, x):
    return (pow(a, -1, n)*(x-b))%n


def decrypt(message):
    decrypted = ""
    A = []
    B = []
    for i in range(6):
        for j in range(2, n):
            for k in range(1, n):
                if f_inversed(j, k, n, deb_chiffre[i]) == deb_clair[i] and f_inversed(j, k, n, deb_chiffre[i+6]) == deb_clair[i+6]:
                    A.append(j)
                    B.append(k)
    for i in range(len(message)):
        x = charset.index(message[i])
        x = f_inversed(A[i%6], B[i%6], n, x)
        decrypted += charset[x]
    return decrypted


print(decrypt(encrypted))
