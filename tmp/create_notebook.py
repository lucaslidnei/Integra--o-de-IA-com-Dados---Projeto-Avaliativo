from pathlib import Path

import nbformat


notebook = nbformat.v4.new_notebook()
notebook.metadata = {
    "kernelspec": {
        "display_name": "Python 3 (ipykernel)",
        "language": "python",
        "name": "python3",
    },
    "language_info": {"name": "python", "version": "3.13"},
}
notebook.cells = [
    nbformat.v4.new_markdown_cell(
        "# Detecção de Ocupação com Sensores Ambientais\n\n"
        "Projeto avaliativo de Integração de IA com Dados.\n\n"
        "**Estado:** estrutura inicial. As células de código serão preenchidas pelo estudante "
        "ao longo das fases; ainda não existem experimentos ou resultados.\n\n"
        "**Objetivo:** comparar KNN e Árvore de Decisão para prever `Occupancy` "
        "(0: desocupado; 1: ocupado).\n\n"
        "**Autoria:** registre seu nome e explique suas próprias decisões e observações."
    ),
    nbformat.v4.new_markdown_cell(
        "## Preparação do ambiente\n\n"
        "Use o ambiente virtual e as dependências descritas no README. "
        "Verifique o diretório de trabalho antes de definir o caminho relativo do CSV. "
        "Se o kernel estiver em `notebooks/`, a base estará em `../data/occupancy_completo.csv`.\n\n"
        "Adicione aqui os imports que utilizar e a semente de reprodutibilidade. "
        "Ao concluir uma fase, reinicie o kernel e execute as células em ordem."
    ),
    nbformat.v4.new_code_cell(""),
]

phases = [
    (
        "Fase 1 - Análise Exploratória (EDA)",
        "Carregue a base e apresente dimensões, tipos, informações e resumo estatístico. "
        "Avalie a coluna de data/hora. Produza ao menos três gráficos analíticos "
        "e relacione os padrões observados à estratégia de modelagem.",
        "Descreva os valores e padrões realmente observados nos gráficos, incluindo "
        "a proporção das classes e as relações entre sensores e ocupação.",
    ),
    (
        "Fase 2 - Limpeza e Tratamento de Dados (Data Prep)",
        "Verifique e remova linhas duplicadas. Conte os valores ausentes. "
        "Justifique a estratégia de imputação quando aplicável e produza boxplots "
        "das cinco variáveis ambientais. Preserve a base original.\n\n"
        "Se houver nulos, planeje a estratégia aqui, mas ajuste estatísticas de imputação "
        "somente no treino após a divisão. Documente a dependência antes de calcular "
        "a nova variável. Se não houver nulos, registre essa constatação.",
        "Registre os totais antes e depois da limpeza e explique as decisões sobre "
        "ausentes e valores extremos com base nos dados.",
    ),
    (
        "Fase 3 - Feature Engineering",
        "Proponha uma variável numérica obtida por combinação matemática de sensores. "
        "Explique seu significado, garanta entradas sem nulos e valide os resultados. "
        "Não use o alvo como entrada da nova variável.",
        "Explique a fórmula escolhida, sua relação com o contexto e a verificação "
        "de valores nulos ou inválidos.",
    ),
    (
        "Fase 4 - Divisão e Balanceamento dos Dados",
        "Separe X e y, decida o destino de `date` e divida treino/teste em 80/20, "
        "com estratificação pelo alvo e random_state=42. Confira as proporções. "
        "Explique por que ajustes estatísticos devem usar somente o treino.\n\n"
        "A estratificação preserva a proporção das classes; não iguala suas frequências. "
        "Se houver imputação pendente, ajuste-a no treino e aplique-a ao teste "
        "antes da feature que depende dessas entradas.",
        "Registre os tamanhos, as proporções das classes e a justificativa sobre "
        "vazamento de dados. Discuta também a proximidade temporal das medições.",
    ),
    (
        "Fase 5 - Escalonamento de Variáveis (StandardScaler)",
        "Para o KNN, ajuste e transforme apenas o treino com fit_transform; "
        "use somente transform no teste. Preserve dados sem escalonamento para a árvore. "
        "Explique a influência das escalas em cada algoritmo.",
        "Justifique o escalonamento no KNN e a manutenção da escala original na árvore. "
        "Documente quais colunas entraram em cada modelo.",
    ),
    (
        "Fase 6 - Ajuste de Parâmetros e Combate ao Overfitting",
        "Compare ao menos três valores ímpares de n_neighbors no KNN e três "
        "opções de max_depth na árvore. Registre acurácia de treino e teste, "
        "conforme o enunciado. Use semente fixa na árvore e interprete o sobreajuste.\n\n"
        "Documente que a consulta repetida ao teste para selecionar configurações "
        "pode tornar a avaliação otimista. A validação cruzada dentro do treino "
        "é uma possibilidade de aprimoramento metodológico.",
        "Compare as diferenças de acurácia entre treino e teste, identifique "
        "configurações com indícios de sobreajuste e explicite o critério de seleção.",
    ),
    (
        "Fase 7 - Avaliação da Acurácia e Veredito Final",
        "Exiba a acurácia no teste do melhor KNN e da melhor Árvore de Decisão. "
        "Compare os resultados e justifique o modelo escolhido para o cenário proposto. "
        "Atualize o README e as pendências de entrega.",
        "Registre as acurácias observadas, o veredito e suas limitações. "
        "Não afirme desempenho em produção sem evidências adicionais.",
    ),
]

for title, instructions, interpretation in phases:
    notebook.cells.extend(
        [
            nbformat.v4.new_markdown_cell(f"## {title}\n\n{instructions}"),
            nbformat.v4.new_code_cell(""),
            nbformat.v4.new_markdown_cell(
                f"### Interpretação e justificativas\n\n"
                f"**A preencher após a execução:** {interpretation}"
            ),
        ]
    )

target = Path("notebooks/deteccao_ocupacao.ipynb")
target.parent.mkdir(parents=True, exist_ok=True)
nbformat.validate(notebook)
nbformat.write(notebook, target)
print(f"Notebook criado: {len(notebook.cells)} células; código ainda vazio.")
