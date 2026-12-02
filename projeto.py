class Investimento:
    def __init__ (self, valor_inicial, aporte_mensal, taxa_mensal, meses):
        self.valor_inicial = valor_inicial
        self.aporte_mensal = aporte_mensal
        self.taxa_mensal =  taxa_mensal / 100
        self.meses = meses
        self.historico = []

    def simular(self):
        saldo = self.valor_inicial
        for mes in range (1, self.meses + 1):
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

        print('\n--- RESULTADO ---')
        print(f'Total que foi investido: R$ {investido:,.2f} ')
        print(f'Rendimento (juros): R$ {juros:,.2f}')
        print(f'Valor final total: R$ {final:,.2f}')

    def mostrar_evolucao(self):
        print('\nMês | Saldo')
        for mes, saldo in self.historico:
            print (f'{mes:>3} | R$ {saldo:,.2f}')

def ler_numero(mensagem):
        while True:
            try:
                valor = float(input(mensagem).replace(',', '.'))
                if valor < 0:
                    print('Digite um valor positivo.')
                    continue
                return valor
            except ValueError:
                print('Valor inválido, digite um número.')   
            
print('=== SIMULADOR DE JUROS COMPOSTOS ===')
inicial = ler_numero('Valor inicial (R$): ')
aporte = ler_numero('Aporte mensal (R$): ')
taxa = ler_numero('Taxa de juros ao mês (%): ')
meses = int(ler_numero('Tempo (meses): '))

inv = Investimento(inicial, aporte, taxa, meses)
inv.mostrar_resultado()

if input('\nVer os valores mês a mês? (s/n): ').lower() == 's':
    inv.mostrar_evolucao()



