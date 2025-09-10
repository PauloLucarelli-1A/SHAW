# Class --> Palavra chave no phyton para definir uma classe
# Carro --> Nome que demos à classe. Por converção começa com Letra Maiúscula se for nome composto. usamos Camel Case Ex: Minha casa
# Def ----> Palavra chave no python quer define uma função ou metodo no programa
# __int__ > Método construtor de classe. Ele e chamado automaticamente quando criamos a classe com um novo objeto. serve para iniciar atributos do objeto
# Self ---> Uma referência oa proprio objeto sendo criado'''
class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
    def acelerar(self):
        print(f"O carro {self.marca} {self.modelo} está acelerando")

# Criando dois objetos
carro1 = ("Toyota", "corolla")
carro2 = ("Honda", "Civic")
carro3 = ("Chevrolet", "Impala")

# Chamando métodos
carro1.acelerar() # Usa os atributos do carro1
carro2.acelerar() # Usa os atributos do carro2
carro3.acelerar() # Usa os atributos do carro3