# Integração de IA com Dados - Detecção de Ocupação

**Curso:** Integração de IA com Dados - Projeto Avaliativo

**Aluno:** Lucas Lidnei Rodrigue

## Objetivo e escopo

Construir um pipeline de ciência de dados para prever se um ambiente está ocupado a partir de sensores ambientais, apoiando decisões de iluminação e climatização.

A variável alvo é `Occupancy`: `0` representa ambiente desocupado e `1`, ocupado. A base fornecida contém `date`, `Temperature`, `Humidity`, `Light`, `CO2`, `HumidityRatio` e `Occupancy`.

O trabalho comparará KNN e Árvore de Decisão, com análise exploratória, limpeza, criação de variável, divisão estratificada, escalonamento e análise de sobreajuste. O escopo é um notebook acadêmico; não inclui integração com sensores em tempo real ou acionamento de equipamentos.

## Organização

```text
.
├── data/
│   └── occupancy_completo.csv
├── image/
├── notebooks/
│   └── deteccao_ocupacao.ipynb
├── .gitignore
├── requirements.txt
└── README.md
```
