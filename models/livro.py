from models.autor import Autor
from models.editora import Editora


class Livro:
    def __init__(
        self,
        codigo: int,
        titulo: str,
        editora: Editora,
        autor: Autor,
        ano_publicacao: int,
        disponivel: bool = True
    ) -> None:

        if not str(codigo).strip() or codigo <= 0:
            raise ValueError("Código do livro não pode ser vazio ou <= 0")
        if not titulo.strip():
            raise ValueError("Título do livro não pode ser vazio")
        if editora is None:
            raise ValueError("Editora não pode ser None")
        if autor is None:
            raise ValueError("Autor não pode ser None")
        if not str(ano_publicacao).strip() or ano_publicacao < 0:
            raise ValueError("Ano inválido")

        self.__codigo = codigo
        self.__titulo = titulo
        self.__editora = editora
        self.__autor = autor
        self.__ano_publicacao = ano_publicacao
        self.__disponivel = disponivel

    @property
    def codigo(self) -> int:
        return self.__codigo

    @codigo.setter
    def codigo(self, novo_codigo: int) -> None:
        if not str(novo_codigo).strip() or novo_codigo <= 0:
            raise ValueError("Código inválido")
        self.__codigo = novo_codigo

    @property
    def titulo(self) -> str:
        return self.__titulo

    @titulo.setter
    def titulo(self, novo_titulo: str) -> None:
        if not novo_titulo.strip():
            raise ValueError("Título inválido")
        self.__titulo = novo_titulo

    @property
    def editora(self) -> Editora:
        return self.__editora

    @editora.setter
    def editora(self, nova_editora: Editora) -> None:
        if nova_editora is None:
            raise ValueError("Editora inválida")
        self.__editora = nova_editora

    @property
    def autor(self) -> Autor:
        return self.__autor

    @autor.setter
    def autor(self, novo_autor: Autor) -> None:
        if novo_autor is None:
            raise ValueError("Autor inválido")
        self.__autor = novo_autor

    @property
    def ano_publicacao(self) -> int:
        return self.__ano_publicacao

    @ano_publicacao.setter
    def ano_publicacao(self, novo_ano: int) -> None:
        if novo_ano < 0 or not str(novo_ano).strip():
            raise ValueError("Ano inválido")
        self.__ano_publicacao = novo_ano

    @property
    def disponivel(self) -> bool:
        return self.__disponivel

    @disponivel.setter
    def disponivel(self, status: bool) -> None:
        self.__disponivel = bool(status)

    def __str__(self):
        status = "Sim" if self.__disponivel else "Não"
        return (
            f"Código: {self.__codigo}\n"
            f"Título: {self.__titulo}\n"
            f"Editora: {self.__editora.nome}\n"
            f"Autor: {self.__autor.nome}\n"
            f"Ano: {self.__ano_publicacao}\n"
            f"Disponível: {status}"
        )
