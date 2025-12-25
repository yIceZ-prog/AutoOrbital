def formatar_cpf(cpf):
    cpf_numeros = ''.join(filter(str.isdigit, cpf))
    if len(cpf_numeros) != 11:
        return None
    return '{}.{}.{}-{}'.format(
        cpf_numeros[:3],
        cpf_numeros[3:6],
        cpf_numeros[6:9],
        cpf_numeros[9:]
    )