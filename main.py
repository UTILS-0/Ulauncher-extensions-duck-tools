from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.event import KeywordQueryEvent
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.CopyToClipboardAction import CopyToClipboardAction
from ulauncher.api.shared.action.HideWindowAction import HideWindowAction

from utils.identifier_generator import generate_uuid, generate_cpf, generate_cnpj
from utils.auth_tools import generate_jwt, generate_token
from utils.test_data import generate_email, generate_password, generate_nickname
from utils.hash_tools import generate_sha256
from utils.text_generator import generate_lorem

TOOLS = {
    'id': {
        'name': 'UUID v4',
        'description': 'Gera um identificador único universal',
        'icon': 'images/duck.png'
    },
    'jwt': {
        'name': 'JWT',
        'description': 'Gera um JSON Web Token (use @ jwt ou @ jwt {"payload": "custom"})',
        'icon': 'images/duck.png'
    },
    'token': {
        'name': 'Token',
        'description': 'Gera um token aleatório (use @ token ou @ token 16 para tamanho)',
        'icon': 'images/duck.png'
    },
    'email': {
        'name': 'Email',
        'description': 'Gera um email aleatório (use @ email ou @ email prefixo)',
        'icon': 'images/duck.png'
    },
    'pass': {
        'name': 'Senha',
        'description': 'Gera uma senha segura (use @ password ou @ password 20 para tamanho)',
        'icon': 'images/duck.png'
    },
    'hash': {
        'name': 'Hash SHA-256',
        'description': 'Gera um hash SHA-256 (use @ hash texto)',
        'icon': 'images/duck.png'
    },
    'lorem': {
        'name': 'Lorem ipsum',
        'description': 'Gera texto Lorem Ipsum (use @ lorem ou @ lorem 5 words/sentences/paragraphs)',
        'icon': 'images/duck.png'
    },
    'cpf': {
        'name': 'CPF',
        'description': 'Gera um CPF válido (use @ cpf ou @ cpf false para sem formatação)',
        'icon': 'images/duck.png'
    },
    'cnpj': {
        'name': 'CNPJ',
        'description': 'Gera um CNPJ válido (use @ cnpj ou @ cnpj false para sem formatação)',
        'icon': 'images/duck.png'
    },
    'nick': {
        'name': 'Nickname',
        'description': 'Gera um nome de usuário aleatório',
        'icon': 'images/duck.png'
    },
    'help': {
        'name': 'Ajuda',
        'description': 'Mostra todos os comandos disponíveis',
        'icon': 'images/duck.png'
    }
}

class DuckExtension(Extension):
    def __init__(self):
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())

class KeywordQueryEventListener(EventListener):
    def on_event(self, event, extension):
        query = event.get_argument() or ""

        if not query:
            return self.show_tools_list()

        parts = query.strip().split(' ', 1)
        command = parts[0].lower()

        args = parts[1] if len(parts) > 1 else ""

        if command == "id":
            return self.handle_uuid()
        elif command == "jwt":
            return self.handle_jwt(extension, args)
        elif command == "token":
            return self.handle_token(args)
        elif command == "email":
            return self.handle_email(extension, args)
        elif command == "pass":
            return self.handle_password(args)
        elif command == "hash":
            return self.handle_hash(args)
        elif command == "lorem":
            return self.handle_lorem(args)
        elif command == "cpf":
            return self.handle_cpf(args)
        elif command == "cnpj":
            return self.handle_cnpj(args)
        elif command == "nick":
            return self.handle_nickname()
        elif command == "help":
            return self.show_tools_list()
        else:
            return self.show_suggestions(command)

    def show_tools_list(self):
        items = []
        for key, tool in TOOLS.items():
            items.append(ExtensionResultItem(
                icon=tool['icon'],
                name=f"@ {key}",
                description=tool['description'],
                on_enter=CopyToClipboardAction(f"@{key}")
            ))

        return RenderResultListAction(items)

    def show_suggestions(self, partial_command):
        items = []
        for key, tool in TOOLS.items():
            if key.startswith(partial_command):
                items.append(ExtensionResultItem(
                    icon=tool['icon'],
                    name=f"@ {key}",
                    description=tool['description'],
                    on_enter=CopyToClipboardAction(f"@{key}")
                ))

        if not items:
            items.append(ExtensionResultItem(
                icon='images/duck.png',
                name="Comando não encontrado",
                description="Digite @ help para ver todos os comandos",
                on_enter=HideWindowAction()
            ))

        return RenderResultListAction(items)

    def handle_uuid(self):
        uuid_value = generate_uuid()
        return RenderResultListAction([
            ExtensionResultItem(
                icon=TOOLS['id']['icon'],
                name=uuid_value,
                description="Clique para copiar para a área de transferência",
                on_enter=CopyToClipboardAction(uuid_value)
            )
        ])

    def handle_jwt(self, extension, payload_json=""):
        secret_key = extension.preferences.get('jwt_secret', 'duck_secret_key')
        try:
            if payload_json:
                jwt_token = generate_jwt(secret_key, payload_json)
            else:
                jwt_token = generate_jwt(secret_key)

            if jwt_token == "Erro: JSON inválido":
                return RenderResultListAction([
                    ExtensionResultItem(
                        icon=TOOLS['jwt']['icon'],
                        name="Erro: JSON inválido",
                        description="O payload fornecido não é um JSON válido",
                        on_enter=HideWindowAction()
                    )
                ])

            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['jwt']['icon'],
                    name="JWT gerado com sucesso",
                    description="Clique para copiar para a área de transferência",
                    on_enter=CopyToClipboardAction(jwt_token)
                )
            ])
        except Exception as e:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['jwt']['icon'],
                    name=f"Erro ao gerar JWT: {str(e)}",
                    description="Verifique o payload e tente novamente",
                    on_enter=HideWindowAction()
                )
            ])

    def handle_token(self, args=""):
        try:
            length = 32
            if args and args.isdigit():
                length = int(args)

            token = generate_token(length)
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['token']['icon'],
                    name=token,
                    description=f"Token aleatório ({length} caracteres). Clique para copiar.",
                    on_enter=CopyToClipboardAction(token)
                )
            ])
        except Exception as e:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['token']['icon'],
                    name=f"Erro ao gerar token: {str(e)}",
                    description="Verifique os argumentos e tente novamente",
                    on_enter=HideWindowAction()
                )
            ])

    def handle_email(self, extension, prefix=""):
        domain = extension.preferences.get('email_domain', 'example.com')
        email = generate_email(domain, prefix)
        return RenderResultListAction([
            ExtensionResultItem(
                icon=TOOLS['email']['icon'],
                name=email,
                description="Clique para copiar para a área de transferência",
                on_enter=CopyToClipboardAction(email)
            )
        ])

    def handle_password(self, args=""):
        try:
            length = 16
            if args and args.isdigit():
                length = int(args)

            password = generate_password(length)
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['pass']['icon'],
                    name=password,
                    description=f"Senha segura ({length} caracteres). Clique para copiar.",
                    on_enter=CopyToClipboardAction(password)
                )
            ])
        except Exception as e:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['password']['icon'],
                    name=f"Erro ao gerar senha: {str(e)}",
                    description="Verifique os argumentos e tente novamente",
                    on_enter=HideWindowAction()
                )
            ])

    def handle_hash(self, text=""):
        if not text:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['hash']['icon'],
                    name="Texto vazio",
                    description="Digite texto após @ hash para gerar um hash SHA-256",
                    on_enter=HideWindowAction()
                )
            ])

        hash_value = generate_sha256(text)
        return RenderResultListAction([
            ExtensionResultItem(
                icon=TOOLS['hash']['icon'],
                name=hash_value,
                description=f"Hash SHA-256 de '{text}'",
                on_enter=CopyToClipboardAction(hash_value)
            )
        ])

    def handle_lorem(self, args=""):
        count = 1
        unit = 'paragraphs'

        if args:
            parts = args.split()
            if len(parts) >= 1 and parts[0].isdigit():
                count = int(parts[0])
            if len(parts) >= 2 and parts[1].lower() in ['word', 'words', 'sentence', 'sentences', 'paragraph', 'paragraphs']:
                unit_input = parts[1].lower()
                if unit_input in ['word', 'words']:
                    unit = 'words'
                elif unit_input in ['sentence', 'sentences']:
                    unit = 'sentences'
                else:
                    unit = 'paragraphs'

        try:
            lorem_text = generate_lorem(count, unit)

            description = lorem_text
            if len(description) > 100:
                description = description[:97] + "..."

            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['lorem']['icon'],
                    name=f"Lorem Ipsum ({count} {unit})",
                    description=description,
                    on_enter=CopyToClipboardAction(lorem_text)
                )
            ])
        except Exception as e:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon=TOOLS['lorem']['icon'],
                    name=f"Erro ao gerar Lorem Ipsum: {str(e)}",
                    description="Verifique os argumentos e tente novamente",
                    on_enter=HideWindowAction()
                )
            ])

    def handle_cpf(self, args=""):
        formatted = True
        if args and args.lower() in ['false', 'no', '0']:
            formatted = False

        cpf = generate_cpf(formatted)
        return RenderResultListAction([
            ExtensionResultItem(
                icon=TOOLS['cpf']['icon'],
                name=cpf,
                description="CPF válido. Clique para copiar.",
                on_enter=CopyToClipboardAction(cpf)
            )
        ])

    def handle_cnpj(self, args=""):
        formatted = True
        if args and args.lower() in ['false', 'no', '0']:
            formatted = False

        cnpj = generate_cnpj(formatted)
        return RenderResultListAction([
            ExtensionResultItem(
                icon=TOOLS['cnpj']['icon'],
                name=cnpj,
                description="CNPJ válido. Clique para copiar.",
                on_enter=CopyToClipboardAction(cnpj)
            )
        ])

    def handle_nickname(self):
        nickname = generate_nickname()
        return RenderResultListAction([
            ExtensionResultItem(
                icon=TOOLS['nick']['icon'],
                name=nickname,
                description="Nome de usuário aleatório. Clique para copiar.",
                on_enter=CopyToClipboardAction(nickname)
            )
        ])

if __name__ == '__main__':
    DuckExtension().run()