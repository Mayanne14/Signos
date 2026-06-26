def descobrir_signo(dia, mes):
    signos = [
        ((3, 21), (4, 19), "Áries", "Áries: corajoso, determinado e cheio de energia."),
        ((4, 20), (5, 20), "Touro", "Touro: determinado, paciente e com os pés no chão."),
        ((5, 21), (6, 20), "Gêmeos", "Gêmeos: curioso, comunicativo e adaptável."),
        ((6, 21), (7, 22), "Câncer", "Câncer: intuitivo, protetor e sensível."),
        ((7, 23), (8, 22), "Leão", "Leão: generoso, criativo e carismático."),
        ((8, 23), (9, 22), "Virgem", "Virgem: analítico, dedicado e perfeccionista."),
        ((9, 23), (10, 22), "Libra", "Libra: diplomático, justo e harmonioso."),
        ((10, 23), (11, 21), "Escorpião", "Escorpião: intenso, perspicaz e determinado."),
        ((11, 22), (12, 21), "Sagitário", "Sagitário: aventureiro, otimista e independente."),
        ((12, 22), (1, 19), "Capricórnio", "Capricórnio: ambicioso, disciplinado e responsável."),
        ((1, 20), (2, 18), "Aquário", "Aquário: inovador, independente e humanitário."),
        ((2, 19), (3, 20), "Peixes", "Peixes: empático, criativo e intuitivo."),
    ]

    for inicio, fim, signo, frase in signos:
        if (mes == inicio[0] and dia >= inicio[1]) or (mes == fim[0] and dia <= fim[1]):
            return signo, frase


dia = int(input("Digite o dia do seu nascimento:"))
mes = int(input("Digite o mês do seu nascimento:"))

signo, frase = descobrir_signo(dia, mes)

print(f"\nSeu signo é .")
print(frase)