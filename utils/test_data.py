import random
import string
import time

def generate_email(domain="example.com", prefix=None):
    """
    Gera um email aleatório para testes

    Args:
        domain (str): Domínio do email
        prefix (str): Prefixo opcional para o email

    Returns:
        str: Email gerado
    """
    if not prefix:
        chars = string.ascii_lowercase + string.digits
        random_str = ''.join(random.choice(chars) for _ in range(8))
        timestamp = int(time.time()) % 10000
        prefix = f"test.{random_str}.{timestamp}"

    return f"{prefix}@{domain}"

def generate_password(length=16):
    """
    Gera uma senha segura com requisitos de segurança

    Args:
        length (int): Comprimento da senha

    Returns:
        str: Senha segura
    """
    if length < 8:
        length = 8

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)
    symbol = random.choice('!@#$%^&*()_+-=[]{}|;:,.<>?')

    remaining_length = length - 4
    chars = string.ascii_letters + string.digits + '!@#$%^&*()_+-=[]{}|;:,.<>?'
    remaining_chars = ''.join(random.choice(chars) for _ in range(remaining_length))

    password = lowercase + uppercase + digit + symbol + remaining_chars
    password_list = list(password)
    random.shuffle(password_list)

    return ''.join(password_list)

def generate_nickname(separator='_'):
    """
    Gera um nickname aleatório

    Args:
        separator (str): Caractere para separar palavras

    Returns:
        str: Nickname gerado
    """
    adjectives = ['cool', 'awesome', 'brilliant', 'clever', 'epic', 'fantastic', 'great', 'happy',
                  'incredible', 'jolly', 'kind', 'legendary', 'mega', 'nice', 'outstanding', 'perfect',
                  'quick', 'rad', 'super', 'terrific', 'ultimate', 'vital', 'wonderful', 'xcellent',
                  'young', 'zealous']

    nouns = ['coder', 'dev', 'hacker', 'ninja', 'wizard', 'programmer', 'guru', 'master',
             'champion', 'expert', 'genius', 'hero', 'pioneer', 'star', 'titan', 'veteran',
             'warrior', 'ace', 'boss', 'chief', 'eagle', 'fox', 'lion', 'wolf']

    adjective = random.choice(adjectives)
    noun = random.choice(nouns)
    number = random.randint(1, 99)

    return f"{adjective}{separator}{noun}{separator}{number}"