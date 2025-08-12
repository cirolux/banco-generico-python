import os
import platform

def limpar_tela():
    """Limpa o terminal, funcionando em Windows, Linux e macOS."""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

def exibir_cabecalho(nome, tipo_conta, saldo):
    """Exibe as informações do cliente."""
    print("-------Banco Genérico-------"),
    print(f"\nCliente: {nome}")
    print(f"\nConta: {tipo_conta}")
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("----------------------------")

def retirada(saldo_atual):
    """Processa a operação de saque."""
    valor_saque = float(input("Digite o valor a ser retirado: "))
    if valor_saque > saldo_atual:
        print("\nOperação não realizada. Saldo insuficiente.")
    elif valor_saque <= 0:
        print("\nOperação não realizada. O valor deve ser positivo.")
    else:
        saldo_atual -= valor_saque
        print(f"\nSaque de R$ {valor_saque:.2f} realizado. Seu novo saldo é de R$ {saldo_atual:.2f}")
    return saldo_atual

def deposito(saldo_atual):
    """Processa a operação de depósito."""
    valor_deposito = float(input("Digite o valor a ser depositado: "))
    if valor_deposito > 0:
        saldo_atual += valor_deposito
        print(f"\nDepósito de R$ {valor_deposito:.2f} realizado. Seu novo saldo é de R$ {saldo_atual:.2f}")
    else:
        print("\nOperação não realizada. O valor do depósito deve ser positivo.")
    return saldo_atual

def exibir_menu_opcoes():
    """Exibe o menu de opções para o usuário."""
    menu_texto = """
    Escolha uma opção:
    1 - Consultar Saldo
    2 - Retirar Valor
    3 - Depositar Valor
    4 - Sair
    => """
    return input(menu_texto)

def main():
    nome = "Nome Genérico"
    tipo_conta = "Corrente"
    saldo = 2450.00

    while True:
        limpar_tela()
        exibir_cabecalho(nome, tipo_conta, saldo)
        opcao = exibir_menu_opcoes()

        if opcao == '1':
            print(f"\nSeu saldo atual é de R$ {saldo:.2f}")
        elif opcao == '2':
            saldo = retirada(saldo)
        elif opcao == '3':
            saldo = deposito(saldo)
        elif opcao == '4':
            print("\nEncerrando aplicação! Obrigado por usar o Banco Genérico.")
            break
        else:
            print("\nOpção inválida! Por favor, escolha uma opção de 1 a 4.")
        
        input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()
