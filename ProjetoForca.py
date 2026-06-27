palavra = input('Digite uma palavra secreta: ').lower().strip()

for x in range(50):
    print()

digitadas = []
acertos = []
erros = 0

while True:
    adivinha = ""
    for letra in palavra:
        if letra in acertos:
            adivinha += letra
        else:
            adivinha += "."

    print(f'ADIVINHE ({len(palavra)} letras): ')
    for letra in adivinha:
        print(letra, end='')
    print()

    # CONDITION OF VICTORY!!
    if adivinha == palavra:
        print(f'Você acertou! A palavra era: {palavra}')
        break

    # Attempts
    tentativas = input('Digite uma letra: ').lower().strip()

    if tentativas in digitadas:
        print('Você já digitou essa letra!')
        continue
    else:
        digitadas += tentativas
        if tentativas in palavra:
            acertos += tentativas
        else:
            erros += 1
            print('Você errou!')

    # DRAWING THE FORCA
    print('X==:==')
    print('X :')

    if erros >= 1:
        print('X  O')
    else:
        print('X')

    linha2 = ""

    if erros == 2:
        linha2 = " | "
    elif erros == 3:
        linha2 = " /| "
    elif erros >= 4:
        linha2 = " /|\\ "

    print(f"X{linha2}")

    linha3 = ""

    if erros == 5:
        linha3 += " / "
    elif erros >= 6:
        linha3 += " / \\ "

    print(f"X{linha3}")
    print("\n========")

    # CONDITION OF END THE GAME!!
    if erros == 6:
        print("Enforcado!")
        print(f"A palavra era: {palavra}.")
        break