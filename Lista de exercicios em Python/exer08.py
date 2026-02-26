# Jogo de Craps: Crie um programa que simule um jogo de Craps. O jogo
# funciona da seguinte maneira:
# O jogador lança dois dados, resultando em um valor entre 2 e 12.
# Na primeira jogada:
# -> Se o resultado for 7 ou 11, o jogador vence automaticamente (chamado de "natural";).
# -> Se o resultado for 2, 3 ou 12, o jogador perde imediatamente (chamado de "craps").
# -> Se o resultado for 4, 5, 6, 8, 9 ou 10, esse valor se torna o &"Ponto"; do jogador.
# Caso um "Ponto"; tenha sido estabelecido, o jogador continua lançando os dados:
# -> Se tirar o mesmo valor do Ponto, ele vence.
# -> Se tirar um 7 antes de repetir o Ponto, ele perde.
# Implemente a lógica para simular esse jogo e exiba o resultado de cada jogada.

from random import randint
cont = 1

def JogarDados():
    dado1 = randint(1, 6)
    dado2 = randint(1, 6)
    resultado = dado1 + dado2
    print(f'O dado 1 deu: {dado1} e o dado 2 deu: {dado2}. \nResultando em: {resultado}')
    return resultado


while True:

    print('-='*20)
    print(f'rodada: {cont}')
    resultado = JogarDados()
    
    if cont == 1:
        if resultado == 7 or resultado == 11:
            print(f'Você venceu, NATURAL')
            break
        elif resultado == 2 or resultado == 3 or resultado == 12:
            print(f'Você Perdeu, CRAPS')
            break
        else:
            cont += 1
            pontos = resultado
    else:
        if resultado == 7:
            print(f'Você Perdeu')
            break     
        elif resultado == pontos:
            print(f'Seu ponto é {pontos} e os dados {resultado}')
            print(f'Você venceu')
            break
        else:
            cont += 1            
    print(f'Seus pontos: {pontos}')
print('-='*8,' FIM ', '-='*8)