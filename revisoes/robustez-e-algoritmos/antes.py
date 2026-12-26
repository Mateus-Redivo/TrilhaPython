# Ponto de partida: funciona, mas pede refatoração
n1 = "Coxinha"
q1 = 34
p1 = 6.0
n2 = "Suco"
q2 = 61
p2 = 4.0
n3 = "Doce"
q3 = 20
p3 = 3.0
t1 = q1 * p1
t2 = q2 * p2
t3 = q3 * p3
print("Ranking por arrecadação")
if t1 >= t2 and t1 >= t3:
    print(f"1. {n1}: R$ {t1:.2f}")
    if t2 >= t3:
        print(f"2. {n2}: R$ {t2:.2f}")
        print(f"3. {n3}: R$ {t3:.2f}")
    else:
        print(f"2. {n3}: R$ {t3:.2f}")
        print(f"3. {n2}: R$ {t2:.2f}")
elif t2 >= t3:
    print(f"1. {n2}: R$ {t2:.2f}")
    if t1 >= t3:
        print(f"2. {n1}: R$ {t1:.2f}")
        print(f"3. {n3}: R$ {t3:.2f}")
    else:
        print(f"2. {n3}: R$ {t3:.2f}")
        print(f"3. {n1}: R$ {t1:.2f}")
else:
    print(f"1. {n3}: R$ {t3:.2f}")
    if t1 >= t2:
        print(f"2. {n1}: R$ {t1:.2f}")
        print(f"3. {n2}: R$ {t2:.2f}")
    else:
        print(f"2. {n2}: R$ {t2:.2f}")
        print(f"3. {n1}: R$ {t1:.2f}")
print(f"Total: R$ {t1 + t2 + t3:.2f}")
