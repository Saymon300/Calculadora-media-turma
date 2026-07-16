def pedir_inteiro_positivo(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor > 0:
                return valor
            print("O valor deve ser maior que zero.")
        except ValueError:
            print("Entrada inválida! Digite um número inteiro.")


def pedir_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem))
            if 0 <= nota <= 10:
                return nota
            print("Nota inválida! Digite um valor entre 0 e 10.")
        except ValueError:
            print("Entrada inválida! Digite um número.")


while True:
    num_alunos = pedir_inteiro_positivo("Digite o número de alunos: ")

    soma_medias = 0

    for i in range(num_alunos):
        print(f"\nAluno {i + 1}")
        nome = input("Nome do aluno: ").strip() or f"Aluno {i + 1}"

        nota1 = pedir_nota("Digite a primeira nota: ")
        nota2 = pedir_nota("Digite a segunda nota: ")
        nota3 = pedir_nota("Digite a terceira nota: ")

        media = (nota1 + nota2 + nota3) / 3
        soma_medias += media

        status = "Aprovado" if media >= 6.0 else "Reprovado"

        print(f"\nResultado do aluno(a) {nome}:")
        print(f"Notas: {nota1:.1f}, {nota2:.1f}, {nota3:.1f}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {status}")

    media_geral = soma_medias / num_alunos
    print(f"\nMédia geral da turma: {media_geral:.2f}")

    continuar = input("\nDeseja calcular para outra turma? (s/n): ").strip().lower()
    if continuar != "s":
        break
