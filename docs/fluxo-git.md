# Fluxo de Git e GitHub

## Publicação inicial

A estrutura será registrada inicialmente em `feature/estrutura-inicial`. As branches `main` e `develop` partirão desse mesmo commit inicial, antes de qualquer implementação técnica.

Crie no GitHub um repositório público, por exemplo `integracao-ia-dados-projeto-avaliativo`. Deixe-o vazio: não adicione README, licença ou `.gitignore` pelo site, pois esses arquivos já estão preparados localmente.

Depois de criar o repositório, execute na raiz local, substituindo `SEU_USUARIO` e `SEU_REPOSITORIO`:

```powershell
git remote add origin https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
git push -u origin main
git push -u origin develop
git push -u origin feature/estrutura-inicial
```

O Git poderá solicitar autenticação. Não coloque senhas ou tokens em arquivos do projeto nem na URL do remoto. Se `origin` já existir, confira `git remote -v` antes de alterar sua configuração.

## Desenvolvimento por fase

Exemplo para a primeira fase, após publicar a estrutura:

```powershell
git switch develop
git pull --ff-only origin develop
git switch -c feature/fase-01-eda
```

Implemente e revise a fase no notebook. Antes do commit, confira as alterações:

```powershell
git status
git diff --stat
git add notebooks/deteccao_ocupacao.ipynb docs/plano-de-projeto.md README.md
git diff --cached --stat
git commit -m "implementa analise exploratoria dos sensores"
git push -u origin feature/fase-01-eda
```

No GitHub, abra um pull request com destino à `develop`, descreva o que foi implementado e como foi verificado. Faça o merge **sem apagar a feature branch**, conforme o enunciado. Selecione a criação de um merge commit para manter a integração visível no histórico.

Depois do merge remoto, atualize sua cópia local:

```powershell
git switch develop
git pull --ff-only origin develop
```

Crie a próxima feature branch a partir dessa `develop` atualizada. Repita para as sete fases, usando os nomes do plano de projeto. Um commit corresponde a trabalho concluído e conferido; podem existir commits adicionais de correção quando necessário.

## Integração final

Quando as sete fases estiverem revisadas na `develop`, abra um pull request de `develop` para `main`. Depois do merge, confira que o notebook completo, a base e a documentação estão acessíveis na `main` pública.

Não apague as branches de cada fase. Conclua todas as mudanças antes de submeter os links no AVA; o enunciado considera a última atualização do repositório para o prazo e proíbe alterações após a entrega até a avaliação.
