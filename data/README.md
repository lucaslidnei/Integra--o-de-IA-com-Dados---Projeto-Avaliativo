# Dados do projeto

`occupancy_completo.csv` é a base ajustada fornecida para o projeto avaliativo. O enunciado identifica a origem como Occupancy Detection Dataset (UCI/Kaggle). A procedência da versão ajustada deve ser diferenciada da base original ao documentar os resultados; não presumir que ambas têm as mesmas linhas ou tratamentos.

| Coluna | Significado informado no enunciado |
| --- | --- |
| `date` | Data e hora da medição |
| `Temperature` | Temperatura em graus Celsius |
| `Humidity` | Umidade relativa em porcentagem |
| `Light` | Luminosidade em lux |
| `CO2` | Concentração de CO2 em ppm |
| `HumidityRatio` | Razão de umidade já derivada na base |
| `Occupancy` | Alvo binário: 0 desocupado; 1 ocupado |

Preserve o CSV de entrada. Limpeza e transformações deverão acontecer em memória no notebook, permitindo refazer os experimentos a partir do arquivo original.

Na preparação inicial, CSV e TXT apresentaram o mesmo SHA-256:

```text
2E891D2D074264A7E6CDB4BCB77C1B6A364683B1AFC4B7214A0A14AB671F7D6D
```

Somente o CSV será versionado. O TXT permanece no computador e está listado no `.gitignore`.
