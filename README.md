# 🎮 Dashboard Jogos Steam

Este projeto é um dashboard interativo desenvolvido em Python utilizando o Streamlit, focado em analisar e exibir dados sobre jogos na plataforma Steam.

**Membros da Equipa:** Alex Sandro, Northon V.
**Dataset utilizado:** `jogos-steam.csv` e dados da [SteamSpy](https://steamspy.com/year/)
**Aplicação publicada:** [Link para o App no Streamlit](https://jogos-steam.streamlit.app/)

---

### 🤖 O que tem de novo?
**Aba de favoritos:** Agora o projeto possui duas abas, a aba "Catálogo" e a aba "Favoritos", adicionando a funcionalidade de adicionar jogos a lista de favoritos e poder alterar a nota e remover da lista.

**Adicionar aos favoritos:** Abaixo da tabela agora possui uma caixa de seleção para escolher um jogo entre todos que estão no arquivo CSV, e logo abaixo háuma faixa de 0 a 10 onde o usuário pode informar a nota do jogo que deseja adicionar aos favoritos. Quando o usuário clicar no botão iterativo ("⭐ Adicionar aos favoritos"), o jogo é salvo em um arquivo .txt.

**Funções refatoradas:** Algumas funções de tratamento de dados foram refatoradas e possuem métodos diferentes como por exemplo list comprehension, tuplas, .sort(), .items() e .values().

**Nova métrica e coluna na tabela:** Nova métrica de preço médio dos jogos e a nova coluna na tabela no qual transcreve a nota do metascore como excelente, bom, regular ou ruim.

---

### 💻 Bônus POO
**Classe favoritos __init__ (POO):** A construção da lista favoritos foi programada utilizando classe no python, no qual o ("__init__") recebe o caminho do arquivo e o dicionário que recebe os dados.

**__str__:** Informa o valor total dos jogos da lista favoritos.

**Métodos da classe favoritos:** A classe favoritos possui todos os métodos necessários para o tratamento dos dados do dicionário favoritos, sendo eles:
- [x] ler.favoritos() -> faz a leitura do arquivo.
- [x] salvar() -> salva os jogos que o usuário adicionou aos favoritos.
- [x] adicionar() -> copia o jogo para nao mexer no dicionario original que a tabela usa, depois salva.
- [x] editar_nota() -> permite que o usuário edite a nota de um jogo salvo
- [x] remover() -> remove um jogo salvo da lista de favoritos.
- [x] ja_favoritado() -> Usa a interseccao de conjuntos para saber se o jogo ja esta nos favoritos.
- [x] total() -> calcula o valor total dos jogos na lista de favoritos.

---


## 🚀 Funcionalidades Implementadas M2

O projeto cumpre os seguintes requisitos:

- [x] Leitura de dados a partir de um ficheiro CSV.
- [x] Conversão e tratamento dos tipos de colunas (numéricas, texto, etc.).
- [x] Exibição de métricas principais do dataset (Maior publicadora, Jogo melhor avaliado e Jogo com maior tempo médio).
- [x] Classificação e exibição de registos em faixas através de uma coluna numérica na tabela (Metascore).
- [x] Tabela de dados interativa com nomes de colunas formatados e legíveis.
- [x] Motor de busca por texto (case-insensitive) para encontrar jogos específicos.
- [x] Filtro dinâmico por categoria/desenvolvedora, extraído diretamente dos dados, incluindo a opção "Todas".
- [x] Funcionamento simultâneo e integrado da busca por texto e do filtro por categoria.
- [x] Exibição de mensagem de aviso quando nenhum resultado é encontrado na busca.
- [x] Código estruturado e organizado em funções e módulos (`app.py` e `dados.py`).
- [x] Aplicação publicada e acessível no Streamlit Community Cloud.

### 🌟 Funcionalidade Extra M2
**Recomendação de Jogo:** Um botão interativo ("❓ Recomendar um jogo aleatório") localizado abaixo da tabela principal que, ao ser clicado, seleciona e exibe as informações detalhadas de um jogo aleatório do catálogo para o utilizador.

---

## 🛠️ Como rodar o projeto localmente

Siga os passos abaixo no seu terminal (especialmente configurado para Windows PowerShell):

1. **Criar o ambiente virtual:**
   ``````powershell
   python -m venv .venv
   ```

2. **Permitir a execução de scripts no PowerShell e ativar o ambiente:**
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

3. **Instalar as dependências do projeto:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Executar a aplicação:**
   ```powershell
   streamlit run app.py
   ```
