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

## Exemplos de simulação
Considerando um investimento com valor inicial de R$ 1.000,00, aporte mensal de R$ 200,00 e período de 120 meses (10 anos), foram simulados dois cenários com taxas de juros diferentes.

### Cenário 1 – Taxa de juros de 1% ao mês
**Resultados:**
- Total investido: R$ 25.000,00
- Juros recebidos: R$ 24.308,12
- Valor final: R$ 49.308,12

### Cenário 2 – Taxa de juros de 1,5% ao mês
**Resultados:**
- Total investido: R$ 25.000,00
- Juros recebidos: R$ 47.226,96
- Valor final: R$ 72.226,96

**Comparação dos cenários:**
Mantendo o mesmo valor inicial, os mesmos aportes mensais e o mesmo período, o aumento da taxa de juros de 1% para 1,5% ao mês gera uma diferença de R$ 22.918,84 no valor final.
**Observação:** As taxas utilizadas são apenas exemplos. O usuário pode inserir diferentes taxas de juros para realizar suas próprias simulações.
 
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
