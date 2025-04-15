import hashlib

def generate_sha256(text):
    """
    Gera um hash SHA-256 para o texto fornecido

    Args:
        text (str): Texto para gerar o hash

    Returns:
        str: Hash SHA-256 em hexadecimal
    """
    if isinstance(text, str):
        text = text.encode('utf-8')

    return hashlib.sha256(text).hexdigest()