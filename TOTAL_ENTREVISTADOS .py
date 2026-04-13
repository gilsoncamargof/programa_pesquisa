TOTAL_ENTREVISTADOS = 50

print("=" * 50)
print("   PESQUISA DE SATISFAÇÃO - TUDOWEB")
print("=" * 50)

excelente = 0
bom = 0
ruim = 0

for i in range(1, TOTAL_ENTREVISTADOS + 1):
    print(f"\nEntrevistado {i} de {TOTAL_ENTREVISTADOS}")
    print("-" * 30)

    nome = input("Nome: ").strip()
    while not nome:
        print("Nome não pode ser vazio.")
        nome = input("Nome: ").strip()

    while True:
        try:
            idade = int(input("Idade: "))
            if 1 <= idade <= 120:
                break
            else:
                print("Idade inválida. Digite um valor entre 1 e 120.")
        except ValueError:
            print("Digite um número inteiro para a idade.")

    print("Opinião sobre o atendimento:")
    print("  1 - EXCELENTE")
    print("  2 - BOM")
    print("  3 - RUIM")

    while True:
        try:
            opiniao = int(input("Opção (1, 2 ou 3): "))
            if opiniao in (1, 2, 3):
                break
            else:
                print("Opção inválida. Digite 1, 2 ou 3.")
        except ValueError:
            print("Digite um número (1, 2 ou 3).")

    if opiniao == 1:
        excelente += 1
        descricao = "EXCELENTE"
    elif opiniao == 2:
        bom += 1
        descricao = "BOM"
    else:
        ruim += 1
        descricao = "RUIM"

    print(f"Obrigado, {nome}! Resposta registrada: {descricao}")

print("\n" + "=" * 50)
print("        RESULTADO DA PESQUISA")
print("=" * 50)
print(f"Total de entrevistados : {TOTAL_ENTREVISTADOS}")
print(f"Respostas EXCELENTE    : {excelente}")
print(f"Respostas BOM          : {bom}")
print(f"Respostas RUIM         : {ruim}")
print("=" * 50)