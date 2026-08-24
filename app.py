import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Desempenho da API - Limites", layout="centered")

st.title("Tempo de Resposta da API vs. Carga de Requisições")
st.markdown(
    "Modelo baseado em teste de carga da API. A capacidade estimada da "
    "infraestrutura é de aproximadamente **50 requisições por segundo**. "
    "O tempo médio de resposta cresce de forma acentuada à medida que a "
    "carga se aproxima desse limite."
)

st.markdown("### Variáveis do modelo")
st.markdown(
    "- **x**: carga de requisições por segundo (variável independente)\n"
    "- **T(x)**: tempo médio de resposta em milissegundos (variável dependente)\n"
    "- Domínio matemático: x < 50\n"
    "- Domínio operacional recomendado: 0 ≤ x ≤ 45 req/s (região segura)"
)

CAPACIDADE = 50
SLA_MS = 150
REGIAO_CRITICA_INICIO = 45


def tempo_resposta(carga):
    return 1000 / (CAPACIDADE - carga)


st.markdown("---")
carga = st.slider(
    "Carga de requisições por segundo",
    min_value=0.0, max_value=49.9, value=30.0, step=0.1
)

tempo = tempo_resposta(carga)
st.metric("Tempo de resposta previsto", f"{tempo:.1f} ms")

if carga >= REGIAO_CRITICA_INICIO:
    st.error(
        f"Carga dentro da região crítica (>= {REGIAO_CRITICA_INICIO} req/s). "
        "O tempo de resposta cresce rapidamente e se aproxima da assíntota "
        "vertical em x = 50 req/s. Operação não recomendada nesta faixa."
    )
elif tempo > SLA_MS:
    st.warning(
        f"Tempo de resposta previsto ({tempo:.1f} ms) acima do SLA de "
        f"referência ({SLA_MS} ms)."
    )
else:
    st.success("Carga dentro da faixa operacional segura e dentro do SLA de referência.")

xs = np.linspace(0, 49.9, 500)
ys = 1000 / (CAPACIDADE - xs)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(xs, ys, color="#2563eb", label="T(x) = 1000 / (50 - x)")
ax.axvline(CAPACIDADE, color="red", linestyle="--", label="Assíntota vertical (x = 50)")
ax.axvspan(REGIAO_CRITICA_INICIO, CAPACIDADE, color="red", alpha=0.08, label="Região crítica")
ax.axhline(SLA_MS, color="orange", linestyle=":", label=f"SLA de referência ({SLA_MS} ms)")
ax.scatter([carga], [tempo], color="black", zorder=5, label="Carga selecionada")
ax.set_xlim(0, 51)
ax.set_ylim(0, 600)
ax.set_xlabel("Carga (requisições por segundo)")
ax.set_ylabel("Tempo médio de resposta (ms)")
ax.set_title("Tempo de resposta da API em função da carga")
ax.legend(loc="upper left")
ax.grid(alpha=0.3)
st.pyplot(fig)

st.markdown("---")
st.markdown(
    "**Observação técnica:** a capacidade estimada de 50 req/s é um limite "
    "matemático (assíntota), não uma condição de operação normal. Por isso, "
    "recomenda-se operar com folga em relação a essa capacidade, monitorando "
    "o sistema antes de atingir a região crítica."
)
