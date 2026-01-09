# Jogo da forca

import getpass

print(f"--- Bem vindo ao jogo da forca!! ---")
tentativas = 0
palavra = input('palavra: ')
vetor1 = list(palavra)
letras = len(vetor1)
print(f"A palavra possui {letras} letras")
letras_tentadas = []
letras_corretas = []
letras_erradas = []
ganhou = False
erro = 0

while not ganhou and erro < 6:
    letra = getpass.getpass("Digite uma letra: ")
    if letra not in vetor1:
        letras_erradas.append(letra)
        erro = erro + 1

        if erro == 1:
            print(r"+ =============== ⊹ ࣪ ˖   ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|               (×_×;)   ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r".X-----------------------")

        if erro == 2:
            print(r"+ =============== ⊹ ࣪ ˖   ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|               (×_×;)   ")
            print(r"|                 |      ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r".X-----------------------")

        if erro == 3:
            print(r"+ =============== ⊹ ࣪ ˖   ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|               (×_×;)   ")
            print(r"|                /|      ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r".X-----------------------")

        if erro == 4:
            print(r"+ =============== ⊹ ࣪ ˖   ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|               (×_×;)   ")
            print(r"|                /|\     ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r".X-----------------------")

        if erro == 5:
            print(r"+ =============== ⊹ ࣪ ˖   ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|                 |      ")
            print(r"|               (×_×;)   ")
            print(r"|                /|\     ")
            print(r"|                /¨      ")
            print(r"|                        ")
            print(r"|                        ")
            print(r"|                        ")
            print(r".X-----------------------")
    else:
        print("Letra correta!")
        letras_corretas.append(letra)
    if letra in letras_tentadas:
        print("Você já tentou esta letra")
    else:
        letras_tentadas.append(letra)

    palavra = []
    for letra in vetor1:
        if letra in letras_corretas:
            palavra.append(letra)
        else:
            palavra.append("_")
    print(f"Palavra: {palavra}")

    print(f"Letras tentadas até agora: {letras_tentadas}")
    print(f"Letras corretas: {letras_corretas}")
    print(f"Letras erradas: {letras_erradas}")

    if "_" not in palavra:
        ganhou = True
        print("Parabéns, você ganhou  o(>ω<)o !!")
        break


if erro == 6:
    print("---Você perdeu!!---")
    print(r"+ =============== ⊹ ࣪ ˖   ")
    print(r"|                 |      ")
    print(r"|                 |      ")
    print(r"|                 |      ")
    print(r"|                 |      ")
    print(r"|               (×_×;)   ")
    print(r"|                /|\     ")
    print(r"|                /¨\     ")
    print(r"|                        ")
    print(r"|                        ")
    print(r"|                        ")
    print(r".X-----------------------")
