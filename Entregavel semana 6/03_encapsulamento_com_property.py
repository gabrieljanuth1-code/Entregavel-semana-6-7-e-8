# 3. ENCAPSULAMENTO COM @property
#
# Pedido: usar @property para criar getters e setters que validam os dados,
# para o objeto nunca ficar em um estado inválido.
#
# Resolução: os atributos ficam com _ na frente (ex: self._vida) e só mudam
# pelo setter, que confere o valor antes de salvar.
#
#   Jogador.nome   -> não pode ser vazio
#   Jogador.email  -> tem que ter @ e .
#   Jogador.nivel  -> tem que ser de 1 a 100
#   Personagem.vida -> nunca fica negativa (se passar de 0, fica 0)
#   Personagem.vida -> não pode passar da vida máxima


class Jogador:
    """Jogador com nome, e-mail e nível validados."""

    def __init__(self, nome, email, nivel):
        self.nome = nome
        self.email = email
        self.nivel = nivel

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if valor == "":
            raise ValueError("O nome não pode ser vazio")
        self._nome = valor

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if "@" not in valor or "." not in valor:
            raise ValueError("E-mail inválido")
        self._email = valor

    @property
    def nivel(self):
        return self._nivel

    @nivel.setter
    def nivel(self, valor):
        if valor < 1 or valor > 100:
            raise ValueError("O nível tem que ser de 1 a 100")
        self._nivel = valor

    def __str__(self):
        return f"Jogador: {self.nome} | E-mail: {self.email} | Nível: {self.nivel}"


class Personagem:
    """Personagem com vida que nunca fica negativa."""

    def __init__(self, nome, vida_maxima):
        self.nome = nome
        self.vida_maxima = vida_maxima
        self.vida = vida_maxima

    @property
    def vida(self):
        return self._vida

    @vida.setter
    def vida(self, valor):
        if valor < 0:
            valor = 0
        if valor > self.vida_maxima:
            raise ValueError("A vida não pode passar da vida máxima")
        self._vida = valor

    def receber_dano(self, dano):
        if dano < 0:
            raise ValueError("O dano não pode ser negativo")
        self.vida = self.vida - dano

    def __str__(self):
        return f"{self.nome} | Vida: {self.vida}/{self.vida_maxima}"


# Testando
ana = Jogador("Ana", "ana@email.com", 10)
heroi = Personagem("Thor", 100)
print(ana)
print(heroi)

heroi.receber_dano(150)
print("\nDepois de levar 150 de dano a vida fica em 0, e não negativa:")
print(heroi)

print("\nTestando valores errados:")

try:
    ana.email = "anaemail.com"
except ValueError as erro:
    print("Erro:", erro)

try:
    ana.nivel = 500
except ValueError as erro:
    print("Erro:", erro)

try:
    ana.nome = ""
except ValueError as erro:
    print("Erro:", erro)

try:
    heroi.vida = 300
except ValueError as erro:
    print("Erro:", erro)

try:
    heroi.receber_dano(-20)
except ValueError as erro:
    print("Erro:", erro)

print("\nOs objetos continuam certos:")
print(ana)
print(heroi)
