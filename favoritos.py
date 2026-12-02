"""Leitura e gravacao dos jogos favoritos em um arquivo CSV."""

from pathlib import Path
import csv


PASTA = Path(__file__).parent
CAMINHO_FAVORITOS = PASTA / "favoritos.csv"
COLUNAS = ["jogo", "lancamento", "preco", "donos", "desenvolvedora", "publicadora", "tempo_medio_min", "metascore", "nota_pessoal"]

def ler_favoritos():
    """Le o csv de favoritos e devolve um dicionario com o nome do jogo como chave.
    {"nome do jogo": {"jogo": '', "lancamento": '', "preco": '', "donos": '', "desenvolvedora": '', "publicadora":'', "tempo_medio_min": '', "metascore":'', "nota_pessoal": ''}}
    """
    favoritos = {}
    try:
        with open(CAMINHO_FAVORITOS, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                linha["preco"] = float(linha["preco"])
                linha["tempo_medio_min"] = int(linha["tempo_medio_min"])
                linha["metascore"] = int(linha["metascore"])
                linha["nota_pessoal"] = int(linha["nota_pessoal"])
                favoritos[linha["jogo"]] = linha
    except FileNotFoundError:
        print("Arquivo de favoritos ainda nao existe")
    except Exception as error:
        print("Erro: ", error)

    return favoritos

def salvar_favoritos(favoritos):
    with open(CAMINHO_FAVORITOS, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=COLUNAS)
        escritor.writeheader()
        for favorito in favoritos.values():
            escritor.writerow(favorito)

def adicionar_favorito(favoritos, jogo, nota):
    # copia o jogo para nao mexer no dicionario original que a tabela usa
    favorito = jogo.copy()
    favorito["nota_pessoal"] = nota
    favoritos[favorito["jogo"]] = favorito
    salvar_favoritos(favoritos)

def editar_nota(favoritos, nome, nota):
    if nome in favoritos:
        favoritos[nome].update({"nota_pessoal": nota})
        salvar_favoritos(favoritos)

def remover_favorito(favoritos, nome):
    if nome in favoritos:
        del favoritos[nome]
        salvar_favoritos(favoritos)



if __name__ == "__main__":
    import dados

    jogos = dados.carrega_jogos()
    favoritos = ler_favoritos()

    adicionar_favorito(favoritos, jogos[0], 9)
    print(favoritos)
    print("Original tem nota_pessoal?", "nota_pessoal" in jogos[0])

    editar_nota(favoritos, jogos[0]["jogo"], 7)
    print("Nota depois de editar:", ler_favoritos()[jogos[0]["jogo"]]["nota_pessoal"])

    remover_favorito(favoritos, jogos[0]["jogo"])
    print("Favoritos depois de remover:", ler_favoritos())
