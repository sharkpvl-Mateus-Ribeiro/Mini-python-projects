from datetime import datetime
import os
os.chdir(os.path.dirname(os.path.realpath(__file__)))

class Conta:
    def __init__(self, pessoa, money_inicial=0.0):
        self.pessoa = pessoa

        # Garante que não sobrescreve o nome_arquivo se a classe filha já definiu
        if not hasattr(self, "nome_arquivo"):
            self.nome_arquivo = f"{self.pessoa}.txt"

        if os.path.exists(self.nome_arquivo):
            self.ver()
        else:
            self.money = float(money_inicial)
            self.mes = datetime.now().month
            self.salvar()

    def ver(self):
        """Lê o saldo e o mês salvos no arquivo."""
        try:
            with open(self.nome_arquivo, "r", encoding="utf-8") as arquivo:
                linhas = arquivo.readlines()
                if len(linhas) >= 2:
                    self.money = float(linhas[0].strip())
                    self.mes = int(linhas[1].strip())
                elif len(linhas) == 1:
                    self.money = float(linhas[0].strip())
                    self.mes = datetime.now().month
        except (FileNotFoundError, ValueError):
            self.money = 0.0
            self.mes = datetime.now().month

    def salvar(self):
        """Salva o saldo (linha 1) e o mês (linha 2) no arquivo."""
        with open(self.nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write(f"{self.money:.2f}\n")
            arquivo.write(f"{self.mes}\n")

    def depositar(self, valor):
        self.ver()
        if valor > 0:
            self.money += valor
            self.salvar()
            print(f"Depósito de {valor:.2f}€ realizado com sucesso.")
        else:
            print("O valor do depósito deve ser positivo.")

    def sacar(self, valor):
        self.ver()
        if 0 < valor <= self.money:
            self.money -= valor
            self.salvar()
            print(f"Saque de {valor:.2f}€ realizado.")
        else:
            print("Saldo insuficiente ou valor inválido.")

    def aplicar_rendimento(self):
        print("Contas normais não possuem rendimentos de poupança.")

    def __str__(self):
        return f"Conta Normal de {self.pessoa} — Saldo: {self.money:.2f}€"


class ContaPoupanca(Conta):
    def __init__(self, pessoa, money_inicial=0.0, taxa_juros=0.02):
        # Define o nome do arquivo ANTES de inicializar a classe Pai
        self.nome_arquivo = f"{pessoa}_poup.txt"

        super().__init__(pessoa, money_inicial)
        self.taxa_juros = taxa_juros

    def aplicar_rendimento(self):
        self.ver()
        agora = datetime.now()
        diferenca = agora.month - self.mes

        if diferenca <= 0:
            print("Nenhum mês completo se passou desde a última atualização.")
            return

        for i in range(diferenca):
            rendimento = self.money * self.taxa_juros
            self.money += rendimento
            print(
                f"Rendimento do {i+1}º mês: {rendimento:.2f}€ aplicado com sucesso!"
            )

        self.mes = agora.month
        self.salvar()

    def __str__(self):
        return f"Conta Poupança de {self.pessoa} — Saldo: {self.money:.2f}€ (Último mês pago: {self.mes})"


# --- Teste ---
nome_titular = input("Qual o nome do titular da conta? ")
tipo_conta = input("Qual o tipo de conta? [1 - Normal | 2 - Poupança]: ").strip()

if tipo_conta == "2":
    conta1 = ContaPoupanca(nome_titular)
    print(
        f"\nConta Poupança de {nome_titular} carregada/criada. Arquivo: {conta1.nome_arquivo}"
    )
else:
    conta1 = Conta(nome_titular)
    print(
        f"\nConta Normal de {nome_titular} carregada/criada. Arquivo: {conta1.nome_arquivo}"
    )

print("Comandos disponíveis: 'mostre', 'rend', 'dep <valor>', 'sac <valor>', 'sair'")

while True:
    entrada = input("\n> ").strip().lower()

    if entrada == "mostre":
        print(conta1)

    elif entrada == "rend":
        conta1.aplicar_rendimento()

    elif entrada.startswith("dep"):
        tmp = entrada.split()
        if len(tmp) > 1 and tmp[1].replace(".", "", 1).isdigit():
            conta1.depositar(float(tmp[1]))
        else:
            print("Uso correto: dep <valor> (ex: dep 50)")

    elif entrada.startswith("sac"):
        tmp = entrada.split()
        if len(tmp) > 1 and tmp[1].replace(".", "", 1).isdigit():
            conta1.sacar(float(tmp[1]))
        else:
            print("Uso correto: sac <valor> (ex: sac 20)")

    elif entrada == "sair":
        print("Encerrando o programa. Até logo!")
        break

    else:
        print("Comando não reconhecido. Use: mostre, rend, dep, sac ou sair.")