import os

from cryptography.fernet import Fernet


def carregar_chave():
    return open("chave.key", "rb").read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_criptografados = file.read()
    dados_descriptografados = f.decrypt(dados_criptografados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

def finder_files(dir):
    lista = []
    for raiz, _, arquivos in os.walk(dir):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "descriptografia.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def main():
    chave = carregar_chave()
    arquivos = finder_files("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)

if __name__ == "__main__":
    main()