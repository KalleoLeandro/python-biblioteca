class Editora:
    def __init__(self, codigo: int, nome: str, pais: str) -> None:
        if not str(codigo).strip():
            raise ValueError("Código da editora não pode ser vazio")
        if not nome.strip():
            raise ValueError("Nome da editora não pode ser vazio")
        if not pais.strip():
            raise ValueError("País da editora não pode ser vazio")

        self.__codigo = codigo
        self.__nome = nome
        self.__pais = pais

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
    def pais(self) -> str:
        return self.__pais

    @pais.setter
    def pais(self, novo_pais: str) -> None:
        if not novo_pais.strip():
            raise ValueError("País inválido")
        self.__pais = novo_pais
