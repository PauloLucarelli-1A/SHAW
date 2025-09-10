class ContaSemEcapsulamento:
    def __init__(self, titular, saldo, senha):
        self.titular = titular
        self.saldo = saldo
        self.senha = senha

    def ver_saldo(self, senha_digitada):