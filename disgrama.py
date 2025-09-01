# Definindo a classe 'Carro'
# A classe é como um molde para criar objetos
class Carro:

    # O método '__init__' é o construtor da classe.
    # Ele é chamado toda vez que um novo objeto 'Carro' é criado.
    # 'self' se refere ao objeto que está sendo criado.
    # 'marca', 'modelo' e 'ano' são os atributos que cada carro terá.
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
    
    # Este é um método (uma função dentro da classe).
    # Ele descreve uma ação que o objeto pode fazer.
    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")

# Criando um objeto (uma instância da classe 'Carro')
# 'meu_carro' agora é um objeto com as características que definimos.
meu_carro = Carro(marca="Ford", modelo="Ka", ano=2021)

# Chamando o método do objeto para exibir suas informações
meu_carro.exibir_informacoes()

# Você pode criar outro objeto com informações diferentes
outro_carro = Carro(marca="Fiat", modelo="Uno", ano=2015)

# Chamando o mesmo método para exibir as informações do segundo carro
print("\n--- Outro Carro ---")
outro_carro.exibir_informacoes()


