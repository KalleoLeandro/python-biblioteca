from datetime import datetime


class Usuario:
    def __init__(
        self,
        codigo: int,
        nome: str,
        data_nascimento: datetime,
        telefone: str,
        email: str
    ) -> None:

        if not str(codigo).strip() or codigo <= 0:
            raise ValueError("Código do usuário inválido")
        if not nome.strip():
            raise ValueError("Nome do usuário não pode ser vazio")
        if data_nascimento is None:
            raise ValueError("Data de nascimento não pode ser None")
        if not telefone.strip():
            raise ValueError("Telefone não pode ser vazio")
        if not email.strip():
            raise ValueError("Email não pode ser vazio")

        self.__codigo = codigo
        self.__nome = nome
        self.__data_nascimento = data_nascimento
        self.__telefone = telefone
        self.__email = email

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
    def data_nascimento(self) -> datetime:
        return self.__data_nascimento

    @data_nascimento.setter
    def data_nascimento(self, nova_data: "datetime.datetime") -> None:
        if nova_data is None:
            raise ValueError("Data inválida")
        self.__data_nascimento = nova_data

    @property
    def telefone(self) -> str:
        return self.__telefone

    @telefone.setter
    def telefone(self, novo_telefone: str) -> None:
        if not novo_telefone.strip():
            raise ValueError("Telefone inválido")
        self.__telefone = novo_telefone

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, novo_email: str) -> None:
        if "@" not in novo_email or "." not in novo_email:
            raise ValueError("Email inválido")
        self.__email = novo_email

    def __str__(self):
        return (
            f"Usuário {self.__codigo}\n"
            f"Nome: {self.__nome}\n"
            f"Nasc.: {self.__data_nascimento.strftime('%d/%m/%Y')}\n"
            f"Telefone: {self.__telefone}\n"
            f"Email: {self.__email}"
        )
