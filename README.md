# Checkpoint 4 — Limites, Desempenho de APIs e Streamlit

Análise do tempo de resposta de uma API em função da carga de requisições por
segundo, usando limites para caracterizar a região crítica de operação e a
capacidade de saturação do sistema. Inclui notebook técnico completo
(`checkpoint4_dps.ipynb`) e aplicação interativa em Streamlit (`app.py`).

## Estrutura

- `checkpoint4_dps.ipynb` — documento principal: contexto, modelo matemático,
  cálculo de limites com SymPy, simulações, gráficos e geração do `app.py`.
- `app.py` — aplicação Streamlit (também gerada automaticamente ao rodar o notebook).
- `requirements.txt` — dependências do projeto.

## Como instalar as dependências

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install notebook             # apenas se for abrir o notebook localmente
```

## Como executar o notebook

```bash
jupyter notebook checkpoint4_dps.ipynb
```

Execute todas as células em ordem (`Run All`). A célula da seção 6 grava o
arquivo `app.py` no diretório atual, usando exatamente o mesmo modelo
matemático definido e analisado no notebook.

## Como executar a aplicação Streamlit

```bash
streamlit run app.py
```

Isso abrirá a aplicação no navegador, permitindo escolher a carga de
requisições por segundo em um slider e visualizar o tempo de resposta
previsto, o gráfico com a região crítica e a assíntota, e alertas quando a
carga se aproxima da região crítica ou excede o SLA de referência.

## Link da aplicação publicada (opcional)

*(preencher aqui, se o grupo optar por publicar no Streamlit Community Cloud)*
