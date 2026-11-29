# Plano de desenvolvimento

Concluir uma fase, executar o notebook desde o início, registrar as interpretações, fazer commit e publicar a branch antes de avançar. Os itens abaixo são critérios de revisão, não implementações.

O item 5.1 do enunciado menciona seis fases, mas os requisitos e a tabela de avaliação enumeram sete. Este projeto acompanha as sete fases explicitamente avaliadas.

## Etapa inicial - Organização

- [x] Inspecionar o enunciado e os arquivos disponíveis.
- [x] Preparar README, pastas, dependências e notebook com seções.
- [x] Definir branches e critérios de conclusão por fase.
- [ ] Criar o repositório público no GitHub e publicar a estrutura inicial.
- [x] Instalar as dependências no ambiente virtual e verificar imports, conflitos e formato do notebook.

## Fase 1 - Análise exploratória

Branch: `feature/fase-01-eda`. Commit sugerido: `implementa analise exploratoria dos sensores`.

- [ ] Carregar o CSV com caminho relativo.
- [ ] Exibir dimensões, tipos, informações e resumo estatístico numérico.
- [ ] Avaliar o formato de `date` e documentar seu tratamento futuro.
- [ ] Produzir ao menos três gráficos: distribuições, proporção de ocupação e correlação de Pearson são opções.
- [ ] Escrever uma análise baseada nos números e gráficos observados.
- [ ] Relacionar os padrões à estratégia de modelagem, sem inferir causalidade apenas de correlações.

## Fase 2 - Limpeza e tratamento

Branch: `feature/fase-02-limpeza`. Commit sugerido: `implementa limpeza e analise de outliers`.

- [ ] Contar e remover linhas integralmente duplicadas, registrando o antes e depois.
- [ ] Verificar valores ausentes por coluna e explicar a estratégia adotada.
- [ ] Se houver imputação, justificar média ou mediana com a distribuição observada.
- [ ] Se houver simulação de ausentes, identificar o experimento e preservar a base original.
- [ ] Produzir boxplots de Temperature, Humidity, Light, CO2 e HumidityRatio.
- [ ] Justificar o tratamento dos valores extremos; boxplot não prova erro do sensor.

Planeje a limpeza aqui, mas ajuste estatísticas de imputação somente no treino, após a divisão da fase 4. Se não houver valores ausentes, registre essa constatação. Se houver, adie a imputação ajustada e o cálculo da nova variável até que seja possível usar somente estatísticas de treino. Preserve as sete seções e explique essa dependência no notebook.

## Fase 3 - Feature engineering

Branch: `feature/fase-03-feature-engineering`. Commit sugerido: `adiciona variavel ambiental derivada`.

- [ ] Escolher e explicar uma combinação matemática de colunas ambientais.
- [ ] Não usar `Occupancy` como entrada da nova variável.
- [ ] Garantir entradas sem nulos antes do cálculo.
- [ ] Validar a ausência de resultados nulos, infinitos ou divisões inválidas.
- [ ] Diferenciar a nova variável de `HumidityRatio`, que já existe na base.

## Fase 4 - Divisão e proporção das classes

Branch: `feature/fase-04-divisao-dados`. Commit sugerido: `implementa divisao estratificada dos dados`.

- [ ] Separar preditoras de `Occupancy` e decidir o destino de `date`.
- [ ] Dividir em 80% treino e 20% teste com estratificação pelo alvo e semente 42.
- [ ] Conferir tamanhos e proporções das classes nos dois subconjuntos.
- [ ] Explicar a prevenção de vazamento de dados antes do ajuste de transformações estatísticas.

A estratificação preserva proporções, mas não torna as classes igualmente frequentes. O enunciado não exige aplicar reamostragem. Dados de sensores próximos no tempo também podem ser semelhantes; registre essa limitação da divisão aleatória exigida.

## Fase 5 - Escalonamento

Branch: `feature/fase-05-escalonamento`. Commit sugerido: `aplica escalonamento para o knn`.

- [ ] Usar StandardScaler para os dados destinados ao KNN.
- [ ] Ajustar e transformar somente o treino; apenas transformar o teste.
- [ ] Manter uma versão sem escalonamento para a Árvore de Decisão.
- [ ] Explicar a influência de escala nas distâncias do KNN e a lógica de cortes das árvores.

## Fase 6 - Hiperparâmetros e sobreajuste

Branch: `feature/fase-06-hiperparametros`. Commit sugerido: `compara hiperparametros e sobreajuste`.

- [ ] Testar pelo menos três valores ímpares de K no KNN.
- [ ] Testar pelo menos três opções de profundidade na árvore.
- [ ] Fixar a semente da árvore para reprodutibilidade.
- [ ] Registrar acurácia no treino e no teste para cada configuração, conforme solicitado.
- [ ] Interpretar as diferenças entre treino e teste e identificar a configuração mais estável.

Consultar o teste para escolher hiperparâmetros pode tornar a estimativa final otimista. Documente essa limitação do protocolo solicitado. Uma extensão metodológica é selecionar parâmetros por validação cruzada dentro do treino e reservar um conjunto final sem consultas para avaliação.

## Fase 7 - Avaliação e veredito

Branch: `feature/fase-07-avaliacao`. Commit sugerido: `documenta avaliacao final dos classificadores`.

- [ ] Exibir a acurácia no teste do melhor KNN e da melhor árvore.
- [ ] Documentar o critério de escolha e de eventual desempate.
- [ ] Comparar os valores e escrever a conclusão técnica com base no experimento.
- [ ] Explicar as limitações sem tratar a acurácia observada como garantia de desempenho em produção.
- [ ] Atualizar resultados, execução e melhorias no README.

## Encerramento

- [ ] Reiniciar o kernel e executar o notebook inteiro sem erros.
- [ ] Conferir se as saídas salvas correspondem à última versão do código.
- [ ] Publicar todas as fases e preservar suas branches.
- [ ] Integrar `develop` na `main` por pull request.
- [ ] Concluir vídeo e submissão com o checklist de entrega.
