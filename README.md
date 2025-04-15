# 🐤 Duck Tools – Ulauncher Extension

**Duck Tools** é uma extensão para [Ulauncher](https://ulauncher.io/) feita para desenvolvedores e QAs que precisam gerar dados fake rapidamente durante testes e desenvolvimento. Com comandos simples e rápidos, você evita o uso de sites externos e mantém o foco no fluxo de trabalho.

---

![all](screenshots/all.png)

---

## ✨ Funcionalidades

| Comando    | Descrição                                                                 |
|------------|--------------------------------------------------------------------------|
| `@ id`     | Gera um UUID v4                                                          |
| `@ jwt`    | Gera um JSON Web Token (com payload opcional via JSON)                   |
| `@ token`  | Gera um token aleatório (personalizável com tamanho: `@ token 16`)       |
| `@ email`  | Gera um email aleatório (opcionalmente com prefixo: `@ email duck`)      |
| `@ pass`   | Gera uma senha segura aleatória **min 8** (`@ pass 20` para tamanho customizado)   |
| `@ hash`   | Gera um hash SHA-256 de uma string (`@ hash secret123`)                  |
| `@ lorem`  | Gera texto Lorem Ipsum (palavras, sentenças ou parágrafos)               |
| `@ cpf`    | Gera um CPF válido (formatado por padrão, ou `@ cpf false`)              |
| `@ cnpj`   | Gera um CNPJ válido (formatado por padrão, ou `@ cnpj false`)            |
| `@ nick`   | Gera um nome de usuário aleatório                                        |
| `@ help`   | Mostra todos os comandos disponíveis                                     |

---

## 🧑‍💻 Exemplos de uso

Digite os comandos diretamente no Ulauncher:

```bash
@ id
@ email
@ token 32
@ jwt {"payload": {"user_id": 123, "role": "admin"}}
@ hash minha_senha
```