# Integração de IA com Dados - Detecção de Ocupação

**Curso:** Integração de IA com Dados - Projeto Avaliativo

**Aluno:** Lucas Lidnei Rodrigue

## Objetivo e escopo

Este projeto constrói um pipeline de ciência de dados para identificar se um ambiente está ocupado a partir de sensores ambientais. A proposta é apoiar decisões de iluminação e climatização em automação predial, contribuindo para a eficiência energética.

A solução compara **KNN** e **Árvore de Decisão** em um único [notebook Jupyter](notebooks/deteccao_ocupacao.ipynb), organizado em sete fases. O KNN com **K=5** foi selecionado pelo critério de acurácia, com **99,29% no teste** e **29 erros em 4.112 leituras**.

O escopo é um experimento acadêmico executado em lote. A aplicação não integra sensores em tempo real nem aciona equipamentos. Os resultados se referem à base e à divisão avaliadas.

## Tecnologias

- Python 3.13 e JupyterLab para execução do notebook.
- pandas e NumPy para preparação e análise dos dados.
- Matplotlib e Seaborn para visualizações.
- scikit-learn para divisão dos dados, padronização, classificação e métricas.
- Git e GitHub para versionamento.

As versões diretas das dependências estão fixadas em [requirements.txt](requirements.txt).

A reprodução foi verificada em **Windows com Python 3.13.0**, em um ambiente virtual novo instalado a partir desse arquivo. As **21 células de código** foram executadas em ordem, sem erros, com os mesmos resultados finais apresentados abaixo. O `pip check` não identificou conflitos entre as dependências. Os comandos para Linux/macOS são fornecidos como alternativa, mas não foram executados nesta validação.

## Base de dados

A análise utiliza `data/occupancy_completo.csv`, a base ajustada fornecida para a atividade, com **20.560 registros e 7 colunas**. As medições abrangem **02/02/2015 a 18/02/2015**.

| Coluna            | Descrição                               |
| ----------------- | ----------------------------------------- |
| `date`          | Data e hora da medição                  |
| `Temperature`   | Temperatura do ambiente em °C            |
| `Humidity`      | Umidade relativa em %                     |
| `Light`         | Luminosidade em lux                       |
| `CO2`           | Concentração de CO₂ em ppm             |
| `HumidityRatio` | Razão de umidade                         |
| `Occupancy`     | Alvo: `0` = desocupado; `1` = ocupado |

São **15.810 leituras de ambiente desocupado (76,90%)** e **4.750 de ambiente ocupado (23,10%)**. A coluna de data é preservada durante a verificação de duplicatas e retirada antes da modelagem.

Os três arquivos originais da [UCI - Occupancy Detection](https://archive.ics.uci.edu/dataset/357/occupancy%2Bdetection) são mantidos em `data/raw/` para referência. A análise parte do CSV ajustado e realiza sua própria divisão 80/20 na Fase 4.

### Carregamento e arquivos gerados

- Se algum dos arquivos em `data/raw/` estiver faltando, o notebook baixa o ZIP da UCI e extrai apenas os arquivos ausentes. Esse procedimento exige acesso à internet.
- Se `occupancy_completo.csv` estiver ausente, ele é extraído do ZIP local `data/occupancy_completo.zip`, que deve acompanhar o projeto.
- A Fase 2 salva `data/processed/ocupacao_tratada.csv`, com 20.560 linhas e 6 colunas, sem a data.
- A variável criada na Fase 3 é adicionada em memória. Execute o notebook completo para incluí-la na modelagem; ela não está no CSV exportado na Fase 2.
- O mapa de correlação é salvo em `image/correlacao.png`. Os demais gráficos e resultados ficam nas saídas do notebook.

## Organização

```text
.
├── data/
│   ├── occupancy_completo.csv
│   ├── occupancy_completo.zip
│   ├── raw/
│   │   ├── datatraining.txt
│   │   ├── datatest.txt
│   │   └── datatest2.txt
│   └── processed/
│       └── ocupacao_tratada.csv
├── image/
│   └── correlacao.png
├── notebooks/
│   └── deteccao_ocupacao.ipynb
├── .gitattributes
├── .gitignore
├── requirements.txt
└── README.md
```

Ambientes virtuais, caches e a pasta `tmp/` são ignorados pelo Git.

## Como executar

### 1. Obter o projeto

Tenha Python 3.13 e Git instalados. Clone o repositório e acesse a pasta:

```bash
git clone https://github.com/lucaslidnei/Integra--o-de-IA-com-Dados---Projeto-Avaliativo.git deteccao-ocupacao
cd deteccao-ocupacao
```

Durante a preparação da entrega, o desenvolvimento completo está na branch `develop`:

```bash
git switch develop
```

### 2. Preparar o ambiente

No Windows, usando PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Em Linux/macOS, com Python 3.13 disponível:

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m jupyterlab
```

Esses comandos utilizam diretamente o Python do ambiente virtual, sem exigir sua ativação no terminal.

### 3. Executar o notebook

No JupyterLab, abra `notebooks/deteccao_ocupacao.ipynb` e selecione o kernel Python do ambiente virtual. Reinicie o kernel e execute todas as células em ordem, desde os imports até a Fase 7.

O diretório de trabalho do kernel deve ser `notebooks/`, pois os caminhos `../data` e `../image` partem dessa pasta. Não são utilizados caminhos absolutos particulares do computador.

Se aparecer `NameError: name 'df' is not defined`, execute primeiro as células de imports e carregamento. Para refazer uma etapa que altera o DataFrame, prefira reiniciar e executar tudo, evitando variáveis de uma sessão anterior.

## Etapas implementadas

| Fase                      | Implementação                                                                                                                       |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Análise exploratória | Dimensões, tipos, estatísticas, análise da data, histogramas, distribuição das classes e correlação de Pearson                 |
| 2. Limpeza e tratamento   | Verificação e remoção de duplicatas, contagem de nulos, remoção da data após a conferência, boxplots e análise pelo IQR      |
| 3. Feature engineering    | Criação de `razao_co2_luz = CO2 / (Light + 1)`, com verificação de nulos e valores não finitos                                 |
| 4. Divisão dos dados     | 80% treino e 20% teste, com `stratify=y` e `random_state=42`                                                                      |
| 5. Escalonamento          | StandardScaler ajustado somente no treino para o KNN; dados na escala original para a árvore                                         |
| 6. Hiperparâmetros       | KNN com K em `[1, 3, 5, 7, 15]`; árvore com profundidade em `[2, 3, 5, 10, None]`; comparação das acurácias de treino e teste |
| 7. Avaliação final      | Novo treinamento com K=5 e profundidade 3, acurácia no teste, contagem de erros e seleção do modelo                                |

Não foram identificados nulos nem linhas integralmente duplicadas. Por isso, não foi necessária imputação e os 20.560 registros foram preservados. Os valores extremos identificados em temperatura, luminosidade e CO₂ foram mantidos: o critério estatístico de 1,5 × IQR não comprova erro de medição.

A nova variável combina CO₂ e luminosidade, somando 1 ao denominador para evitar divisão por zero. A modelagem utiliza **seis preditoras**: cinco sensores e a variável derivada. `Occupancy` é utilizado somente como alvo.

### Correlação dos sensores

![Mapa de correlação de Pearson dos sensores e da ocupação](image/correlacao.png)

## Resultados

A divisão gerou **16.448 registros de treino** e **4.112 de teste**, preservando as proporções das classes. A estratificação não iguala as frequências das classes.

| Modelo              | Configuração selecionada           | Acurácia no treino | Acurácia no teste | Erros no teste |
| ------------------- | ------------------------------------ | ------------------: | -----------------: | -------------: |
| **KNN**       | **K=5, dados padronizados**    |    **99,53%** |   **99,29%** |   **29** |
| Árvore de Decisão | `max_depth=3`, `random_state=42` |              99,03% |             98,83% |             48 |

O **KNN com K=5 foi selecionado** pela maior acurácia no teste, com vantagem de aproximadamente **0,46 ponto percentual** e **19 erros a menos**. Para referência, prever sempre a classe majoritária resultaria em cerca de 76,90% de acurácia nesta base.

K=1 e a árvore sem limite de profundidade atingiram 100% de acurácia no treino, com diferenças maiores em relação ao teste, indicando maior sobreajuste. As configurações selecionadas apresentaram diferenças menores, de aproximadamente 0,24 e 0,20 ponto percentual, respectivamente.

## Limitações e melhorias futuras

- O conjunto de teste foi consultado para comparar hiperparâmetros, conforme o roteiro da atividade. Isso pode tornar a avaliação final otimista; uma melhoria é selecionar parâmetros por validação cruzada no treino e reservar um teste final.
- Medições próximas no tempo podem aparecer nos dois conjuntos. Uma validação em um período posterior ajudaria a avaliar a generalização temporal.
- A acurácia é o critério principal da atividade. Matriz de confusão, precisão, recall e F1 poderiam complementar a avaliação, especialmente para entender os tipos de erro na presença de classes desiguais.
- O benefício da variável `razao_co2_luz` não foi isolado. Uma comparação dos modelos com e sem essa variável permitiria avaliar sua contribuição.
- O notebook não exporta modelos treinados nem o escalonador. Persistência dos artefatos, integração com sensores e validação em outros ambientes são extensões futuras.
