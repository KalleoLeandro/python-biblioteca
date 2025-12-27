from datetime import datetime
import sys
from typing import List

from models.editora import Editora
from models.livro import Livro
from models.locacao import Locacao
from models.usuario import Usuario
from models.autor import Autor


class Biblioteca:    
    array_livros: List[Livro] = []
    array_usuarios: List[Usuario] = []
    array_locacoes: List[Locacao] = []

    def __init__(self):        
        self.__processar()

    def __processar(self) -> None:
        self.__tamanho_max_livros = int(input("Informe o número de livros que a biblioteca comporta: "))
        self.__tamanho_max_usuarios = int(input("Informe o número de usuários que frequentam a biblioteca: "))
        self.__tamanho_max_locacoes = int(input("Informe a quantidade de locações permitidas: "))

        self.__popular_array()

        while True:
            self.__menu()

    def __menu(self) -> None:
        menu = """Informe a  desejada:
1): Cadastrar Livro
2): Cadastrar Usuario
3): Efetuar Locação de Livros		
4): Efetuar Devolução de Livros
5): Listar Todos os Livros Cadastrados
6): Listar Todos os Usuários Cadastrados
7): Pesquisar Livros por Editora
8): Pesquisar Livros por Autor
9): Pesquisar Locações
10): Listar Locações					
11): Sair dos Sistema\n"""
        escolha = int(input(menu))        
        self.__escolha_usuario(escolha)  
    
    def __escolha_usuario(self, escolha: int) -> None:
        match escolha:
            case 1:
                self.__cadastrar_livro()
            case 2:
                self.__cadastrar_usuario()
            case 3:
                self.__locacao_livro()
            case 4:
                self.__devolucao_livro()
            case 5:
                self.__listar_livros()
            case 6:
                self.__listar_usuarios()
            case 7:
                self.__pesquisar_livros_por_editora()
            case 8:
                self.__pesquisar_livros_por_autor()
            case 9:
                self.__pesquisar_locacoes_por_data()
            case 10:
                self.__listar_locacoes()
            case 11:
                self.__sair_do_sistema()
            case _:
                print(f"Opção inválida! Escolha novamente.")                

    
    def __cadastrar_livro(self) -> None:
        try:      
            if len(self.array_livros) >= self.__tamanho_max_livros:
                print("A biblioteca já atingiu o limite de livros!")
                return

            codigo = int(input("Código do livro: "))
            titulo = input("Título do livro: ")

            codigo_autor = int(input("Código do autor: "))
            nome_autor  = input("Nome do autor: ")
            nacionalidade = input("Nacionalidade do autor: ")
            autor = Autor(codigo_autor, nome_autor, nacionalidade)

            ano_publicacao = int(input("Informe o ano de publicacao: "))

            codigo_editora = int(input("Código da editora: "))
            nome_editora = input("Nome da editora: ")
            pais = input("Nacionalidade da editora: ")
            editora = Editora(codigo_editora, nome_editora, pais)           


            livro = Livro(codigo, titulo, editora, autor, ano_publicacao, True)
            self.array_livros.append(livro)
            print("Livro cadastrado com sucesso!")
        except Exception as e:
            print(f"Erro ao cadastrar o livro - ", e)



    def __cadastrar_usuario(self) -> None:
        try:
            if len(self.array_usuarios) >= self.__tamanho_max_usuarios:
                print("A biblioteca já atingiu o limite de usuários!")
                return

            codigo = int(input("Código do usuário: "))
            nome = input("Nome do usuário: ")
            email = input("Email do usuário: ")
            telefone = input("Telefone: ")
            data_txt = input("Data de nascimento (dd/MM/yyyy): ")

            data_nascimento = datetime.strptime(data_txt, "%d/%m/%Y")

            usuario = Usuario(codigo, nome, data_nascimento, telefone, email)
            self.array_usuarios.append(usuario)
            print("Usuário cadastrado com sucesso!")
        except ValueError as e:            
            print("Erro no cadastro:", e)
        except Exception as e:            
            print("Falha ao cadastrar, dados inválidos:", e)
        

    def __locacao_livro(self) -> None:
        try:
            if len(self.array_locacoes) >= self.__tamanho_max_locacoes:
                print(f"Locações máximas permitidas!")
                return
            codigo_locacao = int(input("Código da locação: "))
            
            locacao = next((l for l in self.array_locacoes if l.codigo == codigo_locacao), None)

            if locacao:
                print("Locação já existe, código usado!")
                return                         

            codigo_usuario = int(input("Código do usuário: "))
            usuario = next((u for u in self.array_usuarios if u.codigo == codigo_usuario), None)

            if not usuario:
                print("Usuário não encontrado!")
                return
            
            quantidade = int(input(f"Informe a quantidade de livros que será emprestada: "))
            quantidade_livros_disponiveis = sum((1 for u in self.array_livros if u.disponivel == True))
            contador = 0
            lista_livros = []
            if quantidade <= quantidade_livros_disponiveis:
                while contador < quantidade:
                    codigo = int(input(f"Informe o códido do livro: "))
                    livro = next((l for l in self.array_livros if l.codigo == codigo), None)
                    if livro is None:
                        print(f"Código não localizado!")
                    else:
                        lista_livros.append(livro)
                        livro.disponivel = False
                        contador += 1
                data_locacao = datetime.now()                
                data_devolucao = input("Data de devolução (dd/MM/yyyy): ")
                locacao = Locacao(codigo_locacao, data_locacao, data_devolucao, lista_livros, usuario)
                self.array_locacoes.append(locacao)        
        except ValueError as e:            
            print("Erro no cadastro:", e)
        except Exception as e:            
            print("Falha ao cadastrar, dados inválidos:", e)

    def __devolucao_livro(self) -> None:
        codigo_locacao = int(input(f"Informe o código da locação: "))
        resultado = next((l for l in self.array_locacoes if l.codigo == codigo_locacao), None)

        if not resultado:
            print("Locação não encontrada!")
            return

        
        for i in range(0, len(resultado.livros),1):
            resultado.livros[i].disponivel = True

        self.array_locacoes = list(filter(lambda n: n.codigo != codigo_locacao, self.array_locacoes))  
        print("Devolução efetuada com sucesso!")                      


    def __listar_livros(self) -> None:        
        for i in range(0, len(self.array_livros), 1):
            print(self.array_livros[i])

    def __listar_usuarios(self) -> None:
        for i in range(0, len(self.array_usuarios), 1):
            print(self.array_usuarios[i])

    def __pesquisar_livros_por_editora(self) -> None:
        codigo_editora = int(input(f"Informe o código da editora: "))        
        resultado = next((l for l in self.array_livros if l.editora.codigo == codigo_editora), None)
        
        if resultado:
            print(resultado)        
        else:
            print(f"Não há editoras com o código informado! ")

    def __pesquisar_livros_por_autor(self) -> None:
        codigo_autor = int(input(f"Informe o código do autor: "))
        resultado = []
        for i in range(0, len(self.array_livros), 1):
            if self.array_livros[i].autor.codigo == codigo_autor:
                resultado.append(self.array_livros[i])
        
        if len(resultado) > 0:
            for i in range(0, len(resultado), 1):
                print(resultado[i])
        else:
            print(f"Não há editoras com o código informado! ")


    def __pesquisar_locacoes_por_data(self) -> None:
        try:
            data_txt = input("Data das locações (dd/MM/yyyy): ").strip()            
            data_busca = datetime.strptime(data_txt, "%d/%m/%Y").date()
            resultado = []
            for loc in self.array_locacoes:
                if isinstance(loc.data_locacao, datetime) and loc.data_locacao.date() == data_busca:   resultado.append(loc)

            if resultado:
                for loc in resultado:
                    print(loc)
            else:
                print("Não há locações nessa data!")         
        except Exception as e:
            print(f"Erro ao localizar locações!", e)
        
    def __listar_locacoes(self) -> None:
        if len(self.array_locacoes) > 0:
            for i in range(0, len(self.array_locacoes), 1):
                print(self.array_locacoes[i])
        else:
            print(f"Não há locações!")

    def __sair_do_sistema(self) -> None:   
        print(f"Saindo...")     
        sys.exit(0)
    
    def __popular_array(self) -> None:
        codigo = 1
        titulo = f"Cthulhu Mythos"

        codigo_autor = 1
        nome_autor  = f"H. P. Lovecraft"
        nacionalidade = f"EUA"
        autor = Autor(codigo_autor, nome_autor, nacionalidade)

        ano_publicacao = 1928

        codigo_editora = 1
        nome_editora = f"Vozes"
        pais = "Brasil"
        editora = Editora(codigo_editora, nome_editora, pais)           


        livro = Livro(codigo, titulo, editora, autor, ano_publicacao, True)
        self.array_livros.append(livro)

        codigo = 1
        nome = "Kalleo"
        email = "teste@teste.com"
        telefone = "4199999-8888"
        data_txt = f"28/10/1988"

        data_nascimento = datetime.strptime(data_txt, "%d/%m/%Y")

        usuario = Usuario(codigo, nome, data_nascimento, telefone, email)
        self.array_usuarios.append(usuario)        






    