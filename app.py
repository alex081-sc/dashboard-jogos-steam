import streamlit as st
import pandas as pd
import random as rd

import dados
import favoritos

STATUS = ["Quero jogar", "Jogando", "Zerado"]
ORDENS = ["Nome", "Menor preço", "Maior preço", "Melhor nota"]

def montar_tabela(jogos):
    tabela = []
    for jogo in jogos:
        # {"jogo": '', "lancamento": '', "preco": '', "donos": '', "desenvolvedora": '', "publicadora":'', "tempo_medio_min": '', "metascore":''}
        linha = {
            "Jogo": jogo["jogo"],
            "Lançamento": jogo["lancamento"],
            "Preço": f"${jogo["preco"]}",
            "Compradores": jogo["donos"],
            "Desenvolvedora": jogo["desenvolvedora"],
            "Publicadora": jogo["publicadora"],
            "Metascore": jogo["metascore"],
            "Avaliação": faixa_metascore(jogo["metascore"]),
            "Tempo medio em minutos": jogo["tempo_medio_min"]
        }
        tabela.append(linha)
    return tabela

def montar_tabela_favoritos(favoritos):
    """Prepara as linhas da tabela de favoritos."""
    tabela = []
    for jogo, favorito in favoritos.items():
        linha = {
            "Jogo": jogo,
            "Preço": f"£ {jogo['preco']:.2f}",
            "Status": jogo["status"],
            "Comentário": jogo["comentario"],
        }
        tabela.append(linha)
    return tabela

def listar_desenvolvedoras(jogos):
    desenvolvedoras = set()
    for jogo in jogos:
        desenvolvedoras.add(jogo["desenvolvedora"])
    return sorted(desenvolvedoras)

def filtrar_por_desenvolvedora(opcao, jogos):
    if opcao == "Todas":
        return jogos
    jogos_categoria = [jogo for jogo in jogos if opcao in jogo["desenvolvedora"]]
    return jogos_categoria

def buscar_jogos(busca, jogos):
    jogos_busc = [jogo for jogo in jogos if busca.lower().strip() in jogo["jogo"].lower().strip()]
    return jogos_busc
    
def sortear_jogo(jogos): # funcao extra
    return rd.choice(jogos)

def faixa_metascore(nota): # outra funcao extra
    if nota >= 75:
        return 'Excelente'
    elif nota >= 50 and nota < 75:
        return 'Bom'
    elif nota >= 25 and nota < 50:
        return 'Regular'
    elif nota < 25:
        return 'Tente denovo mt ruim slk'

def somar_favoritos(favoritos):
    """Soma o preço de todos os favoritos."""
    total = 0
    for favorito in favoritos.values():
        total = total + favorito["preco"]
    return total

def filtrar_por_preco(jogos, minimo, maximo):
    """Devolve só os livros com preço entre o mínimo e o máximo."""
    return [jogo for jogo in jogos if jogo["preco"] >= minimo and jogo["preco"] <= maximo]

def listar_jogos(jogos):
    return [jogo["Jogo"] for jogo in jogos]

def calcular_faixa_precos(jogos):
    """Devolve o menor e o maior preço, em uma tupla: (10.0, 59.99)."""
    menor = jogos[0]["preco"]
    maior = jogos[0]["preco"]
    for jogo in jogos:
        if jogo["preco"] < menor:
            menor = jogo["preco"]
        if jogo["preco"] > maior:
            maior = jogo["preco"]
    return float(menor), float(maior)

def ordenar_jogos(jogos, ordem):
    """Devolve uma nova lista com os livros na ordem escolhida."""
    if ordem == "Menor preço":
        return sorted(jogos, key=lambda jogo: jogo["preco"])
    elif ordem == "Maior preço":
        return sorted(jogos, key=lambda jogo: jogo["preco"], reverse=True)
    elif ordem == "Melhor nota":
        return sorted(jogos, key=lambda jogo: jogo["metascore"], reverse=True)
    else:
        return sorted(jogos, key=lambda jogo: jogo["jogo"])

def mostrar_catalogo(jogos):
    col1, col2, col3, col4 = st.columns(4)
    
    jogo_mais_longo, tempo_jogo = dados.jogo_mais_longo(jogos)
    nota_jogo, melhor_jogo = dados.melhor_jogo(jogos)
    maior_empresa, qntd_jogos_empresa = dados.empresa_com_mais_jogos(jogos)
    preco_medio = dados.preco_medio_jogos(jogos)
    
    col1.metric("Publicadora/Empresa com mais jogos lançados", maior_empresa)
    col1.caption(f"Quantidade de jogos: {qntd_jogos_empresa}")
    
    col2.metric("Jogo melhor avaliado", melhor_jogo)
    col2.caption(f"Nota: {nota_jogo} no Metascore")

    col3.metric("Jogo com maior tempo médio", jogo_mais_longo)
    col3.caption(f"Tempo médio: {tempo_jogo} Minutos")
    
    col4.metric(f"Preço médio dos jogos", f"${preco_medio:.2f}")
    col_busca, col_desenv, col_ordem = st.columns(3)

    #filtros
    busca = col_busca.text_input(label="Nome do Jogo", type="search", live=True)
    opcao = col_desenv.selectbox("Filtrar por desenvolvedoras",["Todas"] + listar_desenvolvedoras(jogos))    
    ordem = col_ordem.selectbox("↕️ Ordenar por", ORDENS)

    #funções para encontrar faixas de preço
    menor, maior = calcular_faixa_precos(jogos)
    minimo, maximo = st.slider("💰 Faixa de preço ($)", menor, maior, (menor, maior))
    
    #encontrar as informações de cada filtro
    encontrados = jogos
    encontrados = filtrar_por_desenvolvedora(opcao, jogos)
    encontrados = buscar_jogos(busca, encontrados)
    encontrados = filtrar_por_preco(encontrados, minimo, maximo)
    encontrados = ordenar_jogos(encontrados, ordem)

    #após encontrar, a tabela é montada utilizando a variavel "encontrados"
    dados_tabela = montar_tabela(encontrados)

    if len(dados_tabela) == 0:
        st.warning("Nenhum jogo encontrado!")
    else:
        tabela = pd.DataFrame(dados_tabela)

        #transformando a nota em uma barra visual
        st.data_editor(
            tabela,
            column_config={
            f"Metascore": st.column_config.ProgressColumn(
                    "Avaliação metascore",
                    help="Avaliação metascore",
                    format="%f",
                    min_value=0,
                    max_value=100,
                    color="auto"
                ),
            },
        hide_index=True,
        )

        titulo = st.selectbox("Escolha um jogo", listar_jogos(dados_tabela))
        nota = st.slider("Sua nota para o jogo", 0, 10, 5)
        if st.button("⭐ Adicionar aos favoritos"):
            #procura o dicionario do jogo escolhido pelo nome
            jogo_escolhido = [jogo for jogo in encontrados if jogo["jogo"] == titulo][0]
            fav = favoritos.ler_favoritos()
            favoritos.adicionar_favorito(fav, jogo_escolhido, nota)
            st.success(f"{titulo} foi adicionado aos favoritos!")

    if st.button("❓ Recomendar um jogo aleatório"):
        jogo_sorteado = sortear_jogo(jogos)

            
        st.subheader(f"🎮 Jogo recomedado: {jogo_sorteado['jogo']}")
            

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Preço", f"${jogo_sorteado['preco']}")
        col2.metric("Desenvolvedora", jogo_sorteado['desenvolvedora'])
        col3.metric("Metascore", f"{jogo_sorteado['metascore']}/100")
        col4.metric("Lançamento", jogo_sorteado['lancamento'])
        st.image("https://static.wikitide.net/nicosnextbotswiki/7/74/Nextbot_steamhappy.png", width=50)
       
def mostrar_favoritos(jogos):
    """Mostra os favoritos e permite editar, remover e simular desconto."""
    fav = favoritos.ler_favoritos()
    if len(fav) == 0:
        st.info("Nenhum favorito ainda.")
        return

    col1, col2 = st.columns(2)
    col1.metric("Favoritos", len(fav))
    col2.metric("Total", f"$ {somar_favoritos(fav):.2f}")
    st.dataframe(montar_tabela_favoritos(fav), hide_index=True, width="stretch")

    todas = set(listar_categorias(jogos))
    favoritadas = categorias_dos_favoritos(fav)
    faltam = todas - favoritadas
    st.caption(f"Seus favoritos cobrem {len(fav)} das {len(todas)} categorias.")
    with st.expander(f"📂 {len(faltam)} categorias ainda sem favoritos"):
        st.write(sorted(faltam))

    jogo = st.selectbox("Escolha um favorito", list(fav.keys()))
    favorito = favoritos[jogo]

    col1, col2 = st.columns(2)
    col1.metric("Preço", f"£ {favorito['preco']:.2f}")
    col2.metric("Com 10% de desconto", f"£ {aplicar_desconto(favorito, 10)['preco']:.2f}")

    status = st.selectbox("Status", STATUS, index=STATUS.index(favorito["status"]))
    comentario = st.text_input("Comentário", favorito["comentario"])

    if st.button("💾 Salvar alterações"):
        favorito.update({"status": status, "comentario": comentario})
        dados.gravar_favoritos(favoritos)
        st.rerun()

    if st.button("🗑️ Remover"):
        del favoritos[titulo]
        dados.gravar_favoritos(favoritos)
        st.rerun()


def main():
    st.set_page_config(page_title="Dashboard de Jogos da Steam", page_icon="🎮", layout="wide")
    st.title("🎮 Dashboard de Jogos da Steam")
    
    # estilização do fundo da dashboard
    st.markdown(
    """
    <style>
    .stAppViewContainer {
        
        background-image: linear-gradient(
            to bottom, 
            rgba(0, 0, 0, 0.6), 
            rgba(20, 30, 48, 10)
        ), 
        url("https://static0.gamerantimages.com/wordpress/wp-content/uploads/2024/09/steam.jpg");
        
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """,
    unsafe_allow_html=True
    ) 

    jogos = dados.carrega_jogos()

    aba_catalogo, aba_favoritos = st.tabs(["👾 Catalogo Jogos", "⭐ Favoritos"])
    with aba_catalogo:
        mostrar_catalogo(jogos)
    with aba_favoritos:
        mostrar_favoritos(jogos)
   
    
    

if __name__ == "__main__":
    main()
    