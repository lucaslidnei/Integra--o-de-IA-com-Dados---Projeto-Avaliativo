# Integração de IA com Dados - Detecção de Ocupação

Projeto avaliativo do SCTEC Aperfeiçoar: construção de um pipeline de ciência de dados para prever se um ambiente está ocupado a partir de sensores ambientais, apoiando decisões de iluminação e climatização.

**Situação atual:** estrutura inicial preparada. As sete fases técnicas ainda serão implementadas pelo estudante no notebook principal. Nenhum modelo foi treinado e não há resultados de acurácia nesta etapa.

## Objetivo e escopo

A variável alvo é `Occupancy`: `0` representa ambiente desocupado e `1`, ocupado. A base fornecida contém `date`, `Temperature`, `Humidity`, `Light`, `CO2`, `HumidityRatio` e `Occupancy`.

O trabalho comparará KNN e Árvore de Decisão, com análise exploratória, limpeza, criação de variável, divisão estratificada, escalonamento e análise de sobreajuste. O escopo é um notebook acadêmico; não inclui integração com sensores em tempo real ou acionamento de equipamentos.

## Organização

```text
.
├── data/
│   ├── README.md
│   └── occupancy_completo.csv
├── docs/
│   ├── plano-de-projeto.md
│   ├── fluxo-git.md
│   └── entrega.md
├── notebooks/
│   └── deteccao_ocupacao.ipynb
├── .gitattributes
├── .gitignore
├── requirements.txt
└── README.md
```

O TXT original permanece localmente, mas não será versionado porque tem o mesmo conteúdo do CSV. O código completo da solução ficará em um único notebook, com sete seções explícitas.

## Ambiente e execução

Ambiente de referência: **Python 3.13**. As bibliotecas planejadas são pandas, NumPy, Matplotlib, Seaborn e scikit-learn, com JupyterLab e ipykernel para executar o notebook. As versões diretas estão fixadas em `requirements.txt`.

Em 29/11/2026, o ambiente virtual local foi preparado com Python 3.13.0. Foram conferidos a instalação das dependências, a ausência de conflitos com `pip check`, os imports das bibliotecas, o comando de versão do JupyterLab e o formato do notebook. A execução integral do pipeline será verificada à medida que as fases forem implementadas.

Na raiz do repositório, no PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Em Linux/macOS com Python 3.13:

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyterlab
```

Abra `notebooks/deteccao_ocupacao.ipynb` no JupyterLab e selecione o kernel do ambiente. Ao implementar a leitura dos dados, use um caminho relativo: `../data/occupancy_completo.csv` quando o diretório de trabalho for `notebooks/`. Verifique o diretório de trabalho antes de executar; não use caminhos particulares do computador.

Nesta etapa, executar o notebook não produz análises: as células de código estão vazias. Após implementar cada fase, reinicie o kernel e execute todas as células em ordem, confirmando que o resultado não depende de variáveis de uma sessão anterior.

## Etapas e versionamento

| Etapa | Situação | Branch prevista |
| --- | --- | --- |
| Estrutura inicial | Preparada localmente; publicação pendente | `feature/estrutura-inicial` |
| 1. Análise exploratória | Pendente | `feature/fase-01-eda` |
| 2. Limpeza e tratamento | Pendente | `feature/fase-02-limpeza` |
| 3. Feature engineering | Pendente | `feature/fase-03-feature-engineering` |
| 4. Divisão treino/teste | Pendente | `feature/fase-04-divisao-dados` |
| 5. Escalonamento | Pendente | `feature/fase-05-escalonamento` |
| 6. Ajuste e sobreajuste | Pendente | `feature/fase-06-hiperparametros` |
| 7. Avaliação final | Pendente | `feature/fase-07-avaliacao` |

Cada fase partirá da `develop`, terá um commit claro e será integrada por pull request à `develop`, preservando a branch. Ao final, o projeto completo será integrado à `main`.

Consulte os [critérios de conclusão de cada fase](docs/plano-de-projeto.md), o [fluxo de Git e GitHub](docs/fluxo-git.md) e o [checklist de entrega e vídeo](docs/entrega.md).

## Resultados e melhorias futuras

Os resultados serão registrados após os experimentos. A conclusão deverá comparar a acurácia dos modelos e a diferença entre treino e teste com base nos valores observados.

Como extensões futuras, poderão ser avaliadas validação temporal, validação cruzada dentro do treino, outras métricas e testes em sensores de ambientes diferentes. A base temporal e o uso do teste para comparar configurações exigem cuidado ao interpretar a generalização.

## Autoria e apoio

O enunciado restringe o uso de IA à consulta teórica, esclarecimento de dúvidas e exemplos genéricos de sintaxe. A implementação do pipeline e as interpretações dos resultados serão feitas pelo estudante. Esta estrutura inicial não contém a solução das fases.

## Entrega

O enunciado fornecido indica **30/11/2026 às 22h** como prazo, exige repositório público e vídeo de até cinco minutos, com link acessível ao avaliador. O link do vídeo será adicionado após a gravação. Após a submissão no AVA, o enunciado determina que o repositório não seja alterado até a avaliação.
