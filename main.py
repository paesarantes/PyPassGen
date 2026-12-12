import secrets
import string


def configurar_senha():
    tamanho = int(input("Digite o tamanho da senha desejada: "))
    minusculas = input("Incluir letras minúsculas? (s/n): ").lower() == "s"
    maiusculas = input("Incluir letras maiúsculas? (s/n): ").lower() == "s"
    numeros = input("Incluir números? (s/n): ").lower() == "s"
    simbolos = input("Incluir símbolos? (s/n): ").lower() == "s"
    return tamanho, minusculas, maiusculas, numeros, simbolos


def gerar_senha(tamanho, minusculas, maiusculas, numeros, simbolos):
    caracteres = ""
    if minusculas:
        caracteres += string.ascii_lowercase
    if maiusculas:
        caracteres += string.ascii_uppercase
    if numeros:
        caracteres += string.digits
    if simbolos:
        caracteres += string.punctuation

    if not caracteres:
        return "Nenhum tipo de caractere selecionado. Por favor, selecione pelo menos um tipo."

    return "".join(secrets.choice(caracteres) for _ in range(tamanho))


if __name__ == "__main__":

    while True:
        configuracao = configurar_senha()
        senha = gerar_senha(*configuracao)

        print("Senha gerada:", senha)

        repetir = input("\nDeseja gerar outra senha? (s/n): ").lower()

        if repetir != "s":
            print("Encerrando PyPassGen. Até mais!")
            break
