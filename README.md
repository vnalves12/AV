# Cadastro de Produtos — Projeto prático DevOps

Aplicação de terminal em Python para cadastrar, listar e remover produtos. Os dados são salvos em um arquivo JSON.

## Requisitos
- Python 3.10 ou superior
- Git (para a parte de versionamento)

## Executar
Abra o terminal na pasta do projeto e execute:

```bash
python app.py
```

No Windows, se `python` não funcionar, tente `py app.py`.

## Executar os testes
```bash
python -m unittest discover -s tests -v
```

## Verificar/compilar a sintaxe
```bash
python -m compileall -q app.py tests
```

O Python não gera um executável `.exe` nativamente com esse comando: ele verifica e compila os arquivos para bytecode. A aplicação é executada pelo interpretador Python.

## Prática 1 — Git e colaboração
Exemplo de fluxo sugerido:

```bash
git init
git add .
git commit -m "feat: cria cadastro de produtos"
git branch feature/remover-produto
git switch feature/remover-produto
```

Faça uma pequena melhoria na função de remoção ou na interface, depois:

```bash
git add .
git commit -m "feat: adiciona opcao de remover produto"
git switch main
git merge feature/remover-produto
```

Para demonstrar Pull Request, publique o repositório no GitHub, envie a branch e abra um Pull Request para `main`. Em trabalho colaborativo, outra pessoa pode revisar antes do merge.

Exemplos de Conventional Commits:
- `feat: adiciona cadastro de produtos`
- `fix: valida preco negativo`
- `test: adiciona testes de cadastro`
- `docs: atualiza instrucoes de execucao`

## Prática 2 — Integração contínua (CI)
O arquivo `.github/workflows/ci.yml` configura uma pipeline do GitHub Actions. A cada `push` ou `pull_request` para `main`/`master`, ela:
1. Baixa o código.
2. Configura o Python.
3. Verifica a sintaxe com `compileall`.
4. Executa os testes automatizados.

### Como demonstrar
1. Crie um repositório no GitHub.
2. Envie todos os arquivos deste projeto.
3. Abra a aba **Actions** no GitHub.
4. Confira a execução do workflow `CI - Cadastro de Produtos`.
5. Faça uma alteração proposital inválida ou quebre temporariamente um teste, envie novamente e observe a pipeline falhar. Depois corrija e envie de novo para mostrar a pipeline passando.

## Estrutura
```text
projeto_devops_cadastro_produtos/
├── app.py
├── tests/
│   └── test_app.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
└── README.md
```
