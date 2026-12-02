# Simulador de Juros Compostos
Programa desenvolvido em Python para simular o crescimento de um investimento com aportes mensais, permitindo visualizar a evolução do patrimônio ao longo do tempo.

## O que o programa faz
- Solicita o valor inicial, o aporte mensal, a taxa de juros mensal e o período do investimento.
- Calcula o total investido, os juros recebidos e o valor final.
- Apresenta a evolução do saldo mês a mês.
- Compara o resultado de dois investimentos com taxas de juros diferentes.
- Gera gráficos para visualizar o crescimento do investimento e comparar os resultados.
- Valida as entradas do usuário, rejeitando valores negativos e entradas inválidas.

## Como executar
1. Instale o Python 3.
2. Baixe ou clone este repositório.
3. Instale a biblioteca necessária:
   `pip install matplotlib`
4. Execute no terminal:
   `python projeto.py`

## Exemplo
Considerando um investimento com:
- Valor inicial: R$ 1.000,00
- Aporte mensal: R$ 200,00
- Taxa de juros: 1% ao mês
- Período: 12 meses

Resultados:
- Total investido: R$ 3.400,00
- Juros recebidos: R$ 224,35
- Valor final: R$ 3.624,35

## Conceitos utilizados
- Programação orientada a objetos (classes e objetos).
- Listas e tuplas.
- Funções e métodos.
- Estruturas de repetição (`for` e `while`).
- Tratamento de exceções (`try/except`).
- Formatação de strings (f-strings).
- Visualização de dados com Matplotlib.

## Próximos passos
- [ ] Desenvolver uma interface web utilizando Streamlit.
- [ ] Melhorar a apresentação visual dos resultados.

## Gráficos do projeto:
### Evolução do investimento
![Gráfico](grafico.png)
### Comparação entre investimentos
![Comparação](comparacao.png)

## Autor
**Matheus Vilar Pereira**  
Estudante de Engenharia da Computação.
