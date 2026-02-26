#Crie uma classe chamada Retângulo que represente um retângulo. A classe deve possuir atributos para largura e altura, além de métodos para:

#Calcular a área do retângulo.
#Calcular o perímetro do retângulo.
#Redimensionar o retângulo, alterando sua largura e altura.
#Exibir as propriedades (largura e altura) do retângulo.

#Implemente a classe e teste suas funcionalidades instanciando objetos e chamando seus métodos.


class Retangulo:
    def __init__(self, largura: int, altura: int):
        self.largura = largura
        self.altura = altura

    def CalcularArea(self):
        return self.altura * self.largura

    def CalcularPerimetro(self):
        return (self.altura + self.largura) * 2

    def setAlterar(self, largura: int, altura: int): #set serve pra mudar os dados da classe gata. NÃO ESQUECE
        self.largura = largura
        self.altura = altura

    def ExibirDados(self):
        print(f'A altura do retangulo é: {self.altura}')
        print(f'A largura do retangulo é: {self.largura}')

retangulo = Retangulo(5, 4)
retangulo.ExibirDados()
print(f'A area do retangulo é: {retangulo.CalcularArea()}')
print(f'O perimetro do retangulo é: {retangulo.CalcularPerimetro()}')
print('-='*25)
retangulo.setAlterar(2, 3)
retangulo.ExibirDados()
print(f'A area do retangulo é: {retangulo.CalcularArea()}')
print(f'O perimetro do retangulo é: {retangulo.CalcularPerimetro()}')