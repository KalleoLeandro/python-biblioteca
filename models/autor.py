class Autor:
    def __init__(self, codigo: int, nome: str, nacionalidade: str) -> None:
        if not str(codigo).strip():
            raise ValueError("Código do autor não pode ser vazio")
        if not nome.strip():
            raise ValueError("Nome do autor não pode ser vazio")
        if not nacionalidade.strip():
            raise ValueError("Nacionalidade não pode ser vazia")

        self.__codigo = codigo
        self.__nome = nome
        self.__nacionalidade = nacionalidade

    @property
    def codigo(self) -> int:
        return self.__codigo

    @codigo.setter
    def codigo(self, novo_codigo: int) -> None:
        if not str(novo_codigo).strip() or novo_codigo <= 0:
            raise ValueError("Código inválido")
        self.__codigo = novo_codigo

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, novo_nome: str) -> None:
        if not novo_nome.strip():
            raise ValueError("Nome inválido")
        self.__nome = novo_nome

    @property
    def nacionalidade(self) -> str:
        return self.__nacionalidade

    @nacionalidade.setter
    def nacionalidade(self, nova_nacionalidade: str) -> None:
        if not nova_nacionalidade.strip():
            raise ValueError("Nacionalidade inválida")
        self.__nacionalidade = nova_nacionalidade
