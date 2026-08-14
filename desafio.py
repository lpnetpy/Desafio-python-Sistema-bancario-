menu = """

[nc] Criar novo usuário
[cc] Criar nova conta
[lc] Listar contas
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

usuarios = []

contas = []

def criar_usuario(usuarios):
    nome = input("Informe o nome do usuário: ")
    cpf = input("Informe o CPF do usuário (somente números): ")
    endereco = input("Informe o endereço do usuário (logradouro, nro - bairro - cidade/sigla estado): ")

    novo_usuario = {"nome": nome, "cpf": cpf, "endereco": endereco}
    usuarios.append(novo_usuario)

def criar_conta(usuarios, contas):
    cpf = input("Informe o CPF do usuário para criar a conta: ")

    usuario_encontrado = False

    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            nome_encontrado = usuario["nome"]
            usuario_encontrado = True

    if not usuario_encontrado:
        print("Usuário não encontrado. Por favor, crie um usuário antes de criar uma conta.")
        return

    numero_conta = len(contas) + 1
    nova_conta = {"numero_conta": numero_conta, "cpf": cpf, "nome": nome_encontrado}
    contas.append(nova_conta)


def listar_contas(contas):
    if not contas:
        print("Não há contas cadastradas.")

    else:
        for conta in contas:
            print(f"Conta: {conta["numero_conta"]} / Titular: {conta["nome"]} / CPF: {conta["cpf"]}")



saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "nc":
        criar_usuario(usuarios)



    elif opcao == "cc":
        criar_conta(usuarios, contas)



    elif opcao == "lc":
        listar_contas(contas)


    elif opcao == "d":
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print("Operação falhou! O valor do saque excede o limite.")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedido.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "e":
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
