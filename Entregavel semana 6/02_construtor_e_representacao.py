# 2. CONSTRUTOR E REPRESENTAÇÃO
#
# Pedido: colocar o __init__ (construtor) e o __str__ (texto para o usuário)
# em todas as classes.
#
# Resolução: todas as classes têm __init__ para receber os dados e __str__
# para o print() mostrar um texto bonito em vez de <__main__.Mago object...>

from abc import ABC, abstractmethod


class Personagem(ABC):
    """Classe abstrata dos personagens."""

    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    @abstractmethod
    def atacar(self, alvo):
        pass

    def __str__(self):
        return f"{self.nome} | Vida: {self.vida} | Ataque: {self.ataque}"


class Guerreiro(Personagem):
    """Personagem forte que bate de perto."""

    def __init__(self, nome, vida, ataque, forca):
        super().__init__(nome, vida, ataque)
        self.forca = forca

    def atacar(self, alvo):
        alvo.vida = alvo.vida - (self.ataque + self.forca)

    def __str__(self):
        return f"Guerreiro {self.nome} | Vida: {self.vida} | Ataque: {self.ataque} | Força: {self.forca}"


class Mago(Personagem):
    """Personagem que usa mana para atacar."""

    def __init__(self, nome, vida, ataque, mana):
        super().__init__(nome, vida, ataque)
        self.mana = mana

    def atacar(self, alvo):
        alvo.vida = alvo.vida - self.ataque * 2

    def __str__(self):
        return f"Mago {self.nome} | Vida: {self.vida} | Ataque: {self.ataque} | Mana: {self.mana}"


class Arqueiro(Personagem):
    """Personagem que atira flechas."""

    def __init__(self, nome, vida, ataque, flechas):
        super().__init__(nome, vida, ataque)
        self.flechas = flechas

    def atacar(self, alvo):
        alvo.vida = alvo.vida - self.ataque

    def __str__(self):
        return f"Arqueiro {self.nome} | Vida: {self.vida} | Ataque: {self.ataque} | Flechas: {self.flechas}"


class Jogador:
    """A pessoa que joga."""

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        self.personagens = []

    def adicionar_personagem(self, personagem):
        self.personagens.append(personagem)

    def __str__(self):
        return f"Jogador: {self.nome} | E-mail: {self.email} | Personagens: {len(self.personagens)}"


# Testando
jogador = Jogador("Ana", "ana@email.com")
guerreiro = Guerreiro("Thor", 120, 10, 5)
mago = Mago("Merlin", 80, 8, 50)
arqueiro = Arqueiro("Robin", 90, 12, 20)
jogador.adicionar_personagem(guerreiro)
jogador.adicionar_personagem(mago)
jogador.adicionar_personagem(arqueiro)

print(jogador)
print(guerreiro)
print(mago)
print(arqueiro)
