from PIL import Image, ImageEnhance, ImageFilter
import os


def carregar_imagem(caminho):
    try:
        imagem = Image.open(caminho)
        print("Imagem carregada com sucesso.")
        return imagem
    except Exception as e:
        print(f"Erro ao carregar imagem: {e}")
        return None


def ajustar_brilho(imagem, fator):
    enhancer = ImageEnhance.Brightness(imagem)
    return enhancer.enhance(fator)


def ajustar_contraste(imagem, fator):
    enhancer = ImageEnhance.Contrast(imagem)
    return enhancer.enhance(fator)


def redimensionar(imagem, largura, altura):
    return imagem.resize((largura, altura))


def aplicar_filtro(imagem, tipo):
    if tipo == "preto_e_branco":
        return imagem.convert("L")
    elif tipo == "blur":
        return imagem.filter(ImageFilter.BLUR)
    elif tipo == "contorno":
        return imagem.filter(ImageFilter.CONTOUR)
    else:
        print("Filtro desconhecido.")
        return imagem


def salvar_imagem(imagem, caminho_saida):
    try:
        imagem.save(caminho_saida)
        print(f"Imagem salva em: {caminho_saida}")
    except Exception as e:
        print(f"Erro ao salvar imagem: {e}")


def menu():
    print("\nEditor de Imagens - Opções:")
    print("1. Ajustar brilho")
    print("2. Ajustar contraste")
    print("3. Redimensionar")
    print("4. Aplicar filtro")
    print("5. Salvar imagem")
    print("6. Sair")


def main():
    caminho = input("Digite o caminho da imagem: ")
    imagem = carregar_imagem(caminho)
    if not imagem:
        return


    imagem_editada = imagem.copy()


    while True:
        menu()
        escolha = input("Escolha uma opção: ")


        if escolha == "1":
            fator = float(input("Fator de brilho (ex: 1.2 para aumentar, 0.8 para diminuir): "))
            imagem_editada = ajustar_brilho(imagem_editada, fator)


        elif escolha == "2":
            fator = float(input("Fator de contraste (ex: 1.2 para aumentar, 0.8 para diminuir): "))
            imagem_editada = ajustar_contraste(imagem_editada, fator)


        elif escolha == "3":
            largura = int(input("Nova largura: "))
            altura = int(input("Nova altura: "))
            imagem_editada = redimensionar(imagem_editada, largura, altura)


        elif escolha == "4":
            print("Filtros disponíveis: preto_e_branco, blur, contorno")
            tipo = input("Digite o tipo de filtro: ")
            imagem_editada = aplicar_filtro(imagem_editada, tipo)


        elif escolha == "5":
            caminho_saida = input("Digite o nome do arquivo de saída (ex: editada.jpg): ")
            salvar_imagem(imagem_editada, caminho_saida)


        elif escolha == "6":
            print("Encerrando o editor.")
            break


        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()

