lista = [2, 10, 6, 5, 6 , 7 , 9]
n = len(lista)

def bubble(lista):
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista
print(bubble(lista)[0])
print(bubble(lista)[-1])

def sum_f(lista):
    sum = 0
    for x in lista:
        sum += x
    return sum / n
print(sum_f(lista))

def geo(lista):
    ilo = 1
    for x in lista:
        ilo *= x
    return ilo ** (1 / n)

print(geo(lista))

def med(lista):
    s = sorted(lista)  
    n = len(lista)
    if n % 2 == 1:
        return s[n // 2]
    else:
        return (s[n // 2] + s[(n // 2) - 1]) / 2
    
print(med(lista))