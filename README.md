# Desafio-python-Sistema-bancario-
# Desafio Python - Sistema Bancário

Segundo desafio do bootcamp de Python, com novas funcionalidades adicionadas ao sistema bancário simples desenvolvido anteriormente.

## Sobre o projeto

Este projeto expande um sistema bancário básico (com operações de depósito, saque e extrato) adicionando o cadastro de usuários e a criação de contas correntes vinculadas a esses usuários.

## Funcionalidades

- **Criar usuário**: cadastra um novo usuário no sistema, armazenando nome, CPF e endereço.
- **Criar conta corrente**: cria uma nova conta vinculada a um usuário já cadastrado, buscando-o pelo CPF informado.
- **Listar contas**: exibe todas as contas correntes criadas, mostrando número da conta, titular e CPF.
- **Depositar**: realiza depósitos na conta, com validação de valores positivos.
- **Sacar**: realiza saques respeitando limite por operação, limite diário de saques e saldo disponível.
- **Extrato**: exibe o histórico de movimentações e o saldo atual.

## Regras de negócio

- Não é possível criar uma conta corrente para um CPF que não esteja cadastrado como usuário.
- O número da conta é sequencial, iniciando em 1 e seguindo a ordem de criação.
- O saque possui limite de R$ 500,00 por operação e máximo de 3 saques por sessão.
- Só são permitidos depósitos e saques com valores positivos.

## Como executar

1. Certifique-se de ter o Python instalado (versão 3.10 ou superior recomendada).
2. Clone este repositório:
   ```bash
   git clone https://github.com/lpnetpy/Desafio-python-Sistema-bancario-.git
   ```
3. Acesse a pasta do projeto e execute o arquivo principal:
   ```bash
   python nome_do_arquivo.py
   ```
4. Utilize o menu interativo para navegar entre as opções disponíveis.

## Estrutura de dados

**Usuário**
```python
{
    "nome": "Nome do usuário",
    "cpf": "CPF do usuário",
    "endereco": "Endereço do usuário"
}
```

**Conta corrente**
```python
{
    "numero_conta": 1,
    "cpf": "CPF do titular",
    "nome": "Nome do titular"
}
```

## Tecnologias utilizadas

- Python 3

## Autor

Desenvolvido por Luan como parte do bootcamp de Python.
