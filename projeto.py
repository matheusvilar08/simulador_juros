class Investimento:
    def __init__(self, valor_inicial, aporte_mensal, taxa_mensal, meses):
        self.valor_inicial = valor_inicial
        self.aporte_mensal = aporte_mensal
        self.taxa_mensal = taxa_mensal / 100
        self.meses = meses
        self.historico = []

    def simular(self):
        saldo = self.valor_inicial

        for mes in range(1, self.meses + 1):
            saldo = saldo * (1 + self.taxa_mensal)
            saldo = saldo + self.aporte_mensal
            self.historico.append((mes, saldo))

        return saldo

    def total_investido(self):
        return self.valor_inicial + self.aporte_mensal * self.meses

    def mostrar_resultado(self):
        final = self.simular()
        investido = self.total_investido()
        juros = final - investido

        porcentagem_investido = (investido / final) * 100
        porcentagem_juros = (juros / final) * 100

        print('\n' + '=' * 35)
        print('          RESULTADO')
        print('=' * 35)
        print(f'Total investido:    R$ {investido:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))
        print(f'Rendimento (juros): R$ {juros:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))
        print(f'Participação do dinheiro investido: {porcentagem_investido:.2f}%')
        print(f'Participação dos juros: {porcentagem_juros:.2f}%')
        print('-' * 35)
        print(f'Valor final:        R$ {final:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))
        print('=' * 35)

    def mostrar_evolucao(self):
        print('\nMês | Saldo')

        for mes, saldo in self.historico:
            print(f'{mes:>3} | R$ {saldo:,.2f}')

    def mostrar_grafico(self):
        import matplotlib.pyplot as plt
        import matplotlib.ticker as ticker

        meses = [mes for mes, saldo in self.historico]
        saldos = [saldo for mes, saldo in self.historico]
        investido = [self.valor_inicial + self.aporte_mensal * mes for mes in meses]

        plt.figure(figsize=(10, 6))

        plt.plot(meses, saldos, label='Saldo com juros', linewidth=2.5)
        plt.plot(meses, investido, label='Total investido', linestyle='--', linewidth=2)

        plt.fill_between(meses, investido, saldos, alpha=0.2, label='Juros ganhos')

        plt.title('Evolução do Investimento', fontsize=16)
        plt.xlabel('Meses')
        plt.ylabel('Valor (R$)')

        plt.gca().yaxis.set_major_formatter(
            ticker.FuncFormatter(lambda x, pos: f'R$ {x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')))

        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()

        plt.savefig('grafico.png', dpi=150)
        plt.show()

    def comparar_grafico(self, outro_investimento):
        import matplotlib.pyplot as plt
        import matplotlib.ticker as ticker

        meses = [mes for mes, saldo in self.historico]
        saldos_1 = [saldo for mes, saldo in self.historico]

        outro_investimento.simular()
        saldos_2 = [saldo for mes, saldo in outro_investimento.historico]

        plt.figure(figsize=(10, 6))

        plt.plot(meses, saldos_1, label=f'Taxa original: {self.taxa_mensal * 100}%')
        plt.plot(meses, saldos_2, label=f'Nova taxa: {outro_investimento.taxa_mensal * 100}%')

        plt.title('Comparação entre investimentos')
        plt.xlabel('Meses')
        plt.ylabel('Valor (R$)')
        plt.gca().yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: f'R$ {x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')))

        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()

        plt.savefig('comparacao.png', dpi=150)
        plt.show()


def ler_numero(mensagem):
    while True:
        try:
            entrada = input(mensagem).strip()

            if ',' in entrada:
                entrada = entrada.replace('.', '')
                entrada = entrada.replace(',', '.')

            elif '.' in entrada and len(entrada.split('.')[-1]) == 3:
                entrada = entrada.replace('.', '')

            valor = float(entrada)

            if valor < 0:
                print('Digite um valor positivo.')
                continue

            return valor

        except ValueError:
            print('Valor inválido, digite um número.')


# APRESENTAÇÃO DO PROGRAMA
print('=' * 45)
print('       SIMULADOR DE INVESTIMENTOS')
print('             JUROS COMPOSTOS')
print('=' * 45)

print()
print('Bem-vindo ao simulador!')
print('Descubra como seu dinheiro pode crescer ao longo do tempo.')
print()


# ENTRADA DE DADOS
inicial = ler_numero('Valor inicial (R$): ')
aporte = ler_numero('Aporte mensal (R$): ')

taxa = ler_numero('Taxa de juros ao mês (%): ')

while taxa > 100:
    print('A taxa não pode ser maior que 100%.')
    taxa = ler_numero('Taxa de juros ao mês (%): ')

meses = int(ler_numero('Tempo (meses): '))

while meses <= 0:
    print('O tempo precisa ser maior que zero.')
    meses = int(ler_numero('Tempo (meses): '))


# RESULTADO DO INVESTIMENTO ORIGINAL
inv = Investimento(inicial, aporte, taxa, meses)
inv.mostrar_resultado()

if input('\nVer os valores mês a mês? (s/n): ').lower() == 's':
    inv.mostrar_evolucao()


# COMPARAÇÃO DE INVESTIMENTOS
print()
print('--- COMPARAÇÃO DE INVESTIMENTOS ---')

taxa_comparacao = ler_numero('Digite outra taxa de juros ao mês (%): ')

while taxa_comparacao > 100:
    print('A taxa não pode ser maior que 100%.')
    taxa_comparacao = ler_numero('Digite outra taxa de juros ao mês (%): ')

investimento_comparacao = Investimento(inicial, aporte, taxa_comparacao, meses)
resultado_comparacao = investimento_comparacao.simular()

print()
print(f'Valor final com a taxa original ({taxa}%): R$ {inv.simular():,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))
print(f'Valor final com a nova taxa ({taxa_comparacao}%): R$ {resultado_comparacao:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))


# GRAFICOS
inv.comparar_grafico(investimento_comparacao)
inv.mostrar_grafico()


