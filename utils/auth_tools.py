import jwt
import datetime
import json
import random
import string

def generate_jwt(secret_key, payload=None):
    """
    Gera um JWT com payload padrão ou customizado

    Args:
        secret_key (str): Chave secreta para assinar o token
        payload (str ou dict): Payload do JWT, pode ser JSON ou dicionário

    Returns:
        str: Token JWT assinado
    """
    if payload is None:
        payload = {
            'sub': 'user_id_1234',
            'name': 'Test User',
            'email': 'test@example.com',
            'iat': datetime.datetime.utcnow(),
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=1)
        }

    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except json.JSONDecodeError:
            return "Erro: JSON inválido"

    if 'iat' not in payload:
        payload['iat'] = datetime.datetime.utcnow()
    if 'exp' not in payload:
        payload['exp'] = datetime.datetime.utcnow() + datetime.timedelta(days=1)

    return jwt.encode(payload, secret_key, algorithm='HS256')

def generate_token(length=32, include_special=False):
    """
    Gera um token aleatório para uso em autenticação

    Args:
        length (int): Comprimento do token
        include_special (bool): Se True, inclui caracteres especiais

    Returns:
        str: Token aleatório
    """
    chars = string.ascii_letters + string.digits
    if include_special:
        chars += string.punctuation

    return ''.join(random.choice(chars) for _ in range(length))