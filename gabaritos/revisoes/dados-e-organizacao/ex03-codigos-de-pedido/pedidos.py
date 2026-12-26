def valido(texto):
    partes = texto.split(";")
    if len(partes) != 3:
        return False
    for parte in partes:
        if parte.strip() == "":
            return False
    return True


def interpretar(texto):
    partes = texto.split(";")
    itens = []
    for item in partes[2].split(","):
        if item.strip() != "":
            itens.append(item.strip())
    return [partes[0].strip().upper(), partes[1].strip().title(), itens]


def codigo(turma, nome, numero):
    return f"{turma}-{nome[:3].upper()}-{numero:03}"
