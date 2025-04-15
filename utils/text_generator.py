import random

LOREM_BASE = """
Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.
Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.
Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.
Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.
"""

LOREM_WORDS = LOREM_BASE.replace('\n', ' ').replace('.', '').replace(',','').lower().split()

def generate_lorem(count=1, unit='paragraphs'):
    """
    Gera text Lorem Ipsum

    Args:
        count (): Quantidade de unidades a serem geradas
        unit (str): Tipo de unidade ('paragraphs', 'sentences', 'words')

    Returns:
        str: Texto Lorem Ipsum gerado
    """
    if unit == 'paragraphs':
        paragraphs = []
        for _ in range(count):
            num_sentences = random.randint(3,6)
            sentences = generate_lorem(num_sentences, 'sentences')
            paragraphs.append(sentences)

        return '\n'.join(paragraphs)

    elif unit == 'sentences':
        sentences = []
        num_words = random.randint(6, 12)
        words = generate_lorem(num_words, 'words')
        sentence = words[0].upper() + words[1:] + '.'
        sentences.append(sentence)

        return ' '.join(sentences)

    elif unit == 'words':
        if count <= len(LOREM_WORDS):
            start = random.randint(0, len(LOREM_WORDS) - count)
            return ' '.join(LOREM_WORDS[start:start+count])
        else:
            result = []
            while len(result) < count:
                need = count - len(result)
                if need >= len(LOREM_WORDS):
                    result.extend(LOREM_WORDS)
                else:
                    start = random.randint(0, len(LOREM_WORDS) - need)
                    result.extend(LOREM_WORDS[start:start+need])

            return ' '.join(result)

    else:
        return "Unidade inválida. Use 'paragraphs, 'sentences' ou 'words'."