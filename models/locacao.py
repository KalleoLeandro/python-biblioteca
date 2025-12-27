from datetime import datetime
from typing import List
from models.livro import Livro
from models.usuario import Usuario

class Locacao:
    codigo: int
    data_locacao: datetime
    data_devolucao: datetime
    livros: List[Livro]
    usuario: Usuario

    def __init__(
        self,
        codigo: int,
        data_locacao: datetime,
        data_devolucao: datetime,
        livros: List[Livro],
        usuario: Usuario
    ) -> None:
        if codigo <= 0:
            raise ValueError("Código da locação deve ser maior que 0")
        if data_locacao is None or data_devolucao is None:
            raise ValueError("Datas da locação/devolução não podem ser None")
        if not livros:
            raise ValueError("A locação deve conter ao menos 1 livro")
        if usuario is None:
            raise ValueError("Usuário não pode ser None")

        self.__codigo = codigo
        self.__data_locacao = data_locacao
        self.__data_devolucao = data_devolucao
        self.__livros = livros
        self.__usuario = usuario

    @property
    def codigo(self) -> int:
        return self.__codigo

    @codigo.setter
    def codigo(self, novo_codigo: int) -> None:
        if novo_codigo <= 0:
            print("Código inválido!")
        else:
            self.__codigo = novo_codigo

    @property
    def data_locacao(self) -> datetime:
        return self.__data_locacao

    @data_locacao.setter
    def data_locacao(self, nova_data: datetime) -> None:
        if nova_data is None:
            print("Data de locação inválida!")
        else:
            self.__data_locacao = nova_data

    @property
    def data_devolucao(self) -> datetime:
        return self.__data_devolucao

    @data_devolucao.setter
    def data_devolucao(self, nova_data: datetime) -> None:
        if nova_data is None:
            print("Data de devolução inválida!")
        else:
            self.__data_devolucao = nova_data

    @property
    def livros(self) -> List[Livro]:
        return self.__livros

    @livros.setter
    def livros(self, novos_livros: List[Livro]) -> None:
        if not novos_livros:
            print("A lista de livros não pode ser vazia!")
        else:
            self.__livros = novos_livros

    @property
    def usuario(self) -> Usuario:
        return self.__usuario

    @usuario.setter
    def usuario(self, novo_usuario: Usuario) -> None:
        if novo_usuario is None:
            print("Usuário inválido!")
        else:
            self.__usuario = novo_usuario

    def __str__(self) -> str:
        data = self.__data_locacao
        data_fmt = data.strftime("%d/%m/%Y") if isinstance(data, datetime) else "Data inválida"
        return (
            f"Locação {self.__codigo} | "
            f"{len(self.__livros)} livro(s) alugado(s) por {self.__usuario.nome} | "
            f"Locação em {data_fmt}"            
        )
