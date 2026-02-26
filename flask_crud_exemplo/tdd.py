#Passo 1: Criando estrutura básica:

import unittest #importa biblioteca de testes
import requests #fazer requisiçoes HTTP na API

URL = "http://<caminho do endpoint" #Define a URL base do servidor Flask
#########################################################################

#Passo 2: Criando classe Testes

class TesteProfessorAPI(unittest.TestCase): #(unittest.TestCase) transforma essa classe em um conjunto de testes.
##################################################################
    
#Passo 3: Criando método:

    def vemAntesDoTeste(self): 
        #Executa antes de cada teste para resetar os dados
        requests.post(f"{URL}/professor", json={
            "id": 1,
            "nome": "Caio",
            "idade": 27,
            "materia": "Desenvolvimento",
            "observacoes": "Professor legal"
        })

'''O setUp() executa antes de cada teste para garantir que os dados estão sempre no mesmo estado.

Faz um POST para criar um professor antes de rodar cada teste.

Assim, evitamos interferências entre os testes.'''
######################################################################

#Passo 4: Criando um teste:

def teste_01_criar_professor(self):
    #testa a criação de um novo professor
    resposta = requests.post(f"{URL}/professor", json={
        "id": 2,
        "nome": "Ana",
        "idade": 35,
        "materia": "Matemática",
        "observacoes": "Muito experiente"
    })

    self.assertEqual(resposta.status_code, 201, "Erro ao criar Professor!")
    self.assertEqual(resposta.json()["nome"], "Ana", "O nome do professor está incorreto!")

'''
1- Envia uma requisição POST para criar um professor
    
2- Verifica se o status da resposta é 201 (Criado).
    
    2.1- self.assertEqual(resposta.status_code, 201, "Erro ao criar professor!")

    2.2- Se não for 201, o teste falha e exibe "Erro ao criar professor!".

3- Verifica se o nome retornado é "Ana".

    3.1- self.assertEqual(resposta.json()['nome'], "Ana", "O nome do professor está incorreto!")

    3.2- Se a API não retornar "Ana", o teste falha.
'''
######################################################################

#Passo 5: Criando um Teste de Lista Professor

def teste_02_lista_professor(self):
    #Testa se a API retorna uma lista de professores
    resposta = requests.get(f"{URL}/professor")

    self.assertEqual(resposta.status_code, 200, "Erro ao listar professores!")
    self.assertTrue(isinstance(resposta.json(), list), "A resposta não é uma lista!")

'''
1- Faz um GET /Professor para obter a lista de professores.

2- Verifica se o status da resposta é 200 (OK).

3- Verifica se a resposta é uma lista, pois queremos um conjunto de professores.
'''
################################################################

#Passo 6: Criando um Teste de Atualizar um Professor (PUT)

def teste_03_atualizar(self):
    #atualiza prof existente
    resposta = requests.put(f"{URL}/professor/1", json={
        "id": 1,
        "nome": "Caio Silva",
        "idade": 28,
        "materia": "Desenvolvimento Web",
        "observacoes": "Agora é especialista"
    })

    self.assertEqual(resposta.status_code, 200, "Erro ao atualizar professor!")
    self.assertEqual(resposta.json()["nome"], "Caio Silva", "O nome do professor não foi atualizado")

'''
1- Faz um PUT /Professor/1 para alterar o professor.

2- Verifica se a resposta tem status 200 (OK).

3- Verifica se o nome foi atualizado corretamente (Caio Silva).

'''
########################################################################

#Passo 7: Criando um Teste de Deletar Professor (DELETE)

def teste_04_deletar(self):
    #exclusao prof teste
    resposta = requests.delete(f"{URL}/professor/1")

    self.assertEqual(resposta.status_code, 200, "Erro ao deletar!")
    self.assertEqual(resposta.json()["mensagem"], "Professor deletado com sucesso")

'''
1- Faz um DELETE /deletarProfessor/1 para excluir o professor.

2- Verifica se a resposta tem status 200.

3-Verifica se a mensagem retornada é "Professor deletado com sucesso.".
'''
######################################################################

#Passo 8: Executando os Testes

#No final do arquivo, adicionamos:
if __name__ == "__main__":
    unittest.main()

#Isso permite que o script execute os testes automaticamente quando for rodado.
###################################################################
    
#RODAR NA SHELL:
    # <python (nome_do_arquivo).py>


'''
O que acontece se passar?
Se tudo estiver certo, veremos:

test_01_criar_professor ... OK
test_02_listar_professores ... OK
test_03_atualizar_professor ... OK
test_04_deletar_professor ... OK
----------------------------------------------------------------------
Ran 4 tests in 0.512s

OK
'''

'''
O que acontece se falhar?
Se um teste falhar, veremos um erro como:

FAIL: test_01_criar_professor (__main__.TestProfessorAPI)
AssertionError: 400 != 201 : Erro ao criar professor!


Isso indica que o status retornado foi 400, mas esperávamos 201.
Então deve ser corrigido na API.
'''