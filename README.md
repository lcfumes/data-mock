# CSV Stats Terminal

Projeto Dockerizado que lê um CSV mockado com 100 registros e mostra estatísticas direto no terminal.

## Estrutura

```txt
csv-stats-terminal/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── app.py
├── README.md
└── data/
    └── mock_data.csv
```

## Rodar projeto

### Build

```bash
docker compose build
```

### Executar

```bash
docker compose up
```

## Resultado

O container vai imprimir:

- Total de registros
- Média de idade
- Média salarial
- Maior salário
- Menor salário
- Quantidade por status
- Preview dos primeiros registros

Tudo direto no terminal.
