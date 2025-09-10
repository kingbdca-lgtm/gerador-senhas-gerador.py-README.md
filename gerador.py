import random
import string

def gerar_senha(tamanho=8):
    """Gera uma senha aleatória com letras, números e símbolos."""
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

if __name__ == "__main__":
    print("=== Gerador de Senhas Simples ===")
    try:
        tamanho = int(input("Digite o tamanho da senha desejada (mínimo 4): "))
        if tamanho < 4:
            print("O tamanho mínimo da senha é 4.")
        else:
            senha = gerar_senha(tamanho)
            print(f"Sua senha gerada é: {senha}")
    except ValueError:
        print("Por favor, insira um número válido.")
