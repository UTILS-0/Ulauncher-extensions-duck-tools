import uuid
import random

def generate_uuid():
    """Gera um UUID v4"""
    return str(uuid.uuid4())

def generate_cpf(formatted=True):
    """
    Gera um CPF válido para testes

    Args:
        formatted (bool): Se true, retorna CPF com pontuação, senão apenas números

    Returns:
        str: CPF válido
    """
    cpf = [random.randint(0, 9) for _ in range(9)]

    sum_products = sum(a * b for a, b in zip(cpf, range(10, 1, -1)))
    remainder = sum_products % 11
    digit1 = 0 if remainder < 2 else 11 - remainder
    cpf.append(digit1)

    sum_products = sum(a * b for a, b in zip(cpf, range(11, 1, -1)))  # <- aqui estava o erro
    remainder = sum_products % 11
    digit2 = 0 if remainder < 2 else 11 - remainder
    cpf.append(digit2)

    if formatted:
        return f"{cpf[0]}{cpf[1]}{cpf[2]}.{cpf[3]}{cpf[4]}{cpf[5]}.{cpf[6]}{cpf[7]}{cpf[8]}-{cpf[9]}{cpf[10]}"
    else:
        return ''.join(map(str, cpf))

def generate_cnpj(formatted=True):
    """
    Gera um CNPJ válido para testes

    Args:
        formatted (bool): Se True, retorna CNPJ com pontuação, senão apenas números

    Returns:
        str: CNPJ válido
    """

    cnpj = [random.randint(0, 9) for _ in range(12)]

    factors = [5,4,3,2,9,8,7,6,5,4,3,2]
    sum_products = sum(a *b for a, b in zip(cnpj, factors))
    remainder = sum_products % 11
    digit1 = 0 if remainder < 2 else 11 - remainder
    cnpj.append(digit1)

    factors = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    sum_products = sum(a * b for a, b in zip(cnpj, factors))
    remainder = sum_products % 11
    digit2 = 0 if remainder < 2 else 11 - remainder
    cnpj.append(digit2)

    if formatted:
        return f"{cnpj[0]}{cnpj[1]}.{cnpj[2]}{cnpj[3]}{cnpj[4]}.{cnpj[5]}{cnpj[6]}{cnpj[7]}/{cnpj[8]}{cnpj[9]}{cnpj[10]}{cnpj[11]}-{cnpj[12]}{cnpj[13]}"
    else:
        return ''.join(map(str, cnpj))