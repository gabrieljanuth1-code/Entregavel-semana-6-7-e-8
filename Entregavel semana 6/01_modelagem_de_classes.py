# 1. MODELAGEM DE CLASSES
#
# Pedido: pelo menos 4 classes, sendo uma abstrata (com ABC e @abstractmethod)
# e uma hierarquia de herança.
#
# Resolução: fiz um jogo de RPG com 5 classes:
#   Jogador    -> a pessoa que joga e tem os personagens
#   Personagem -> classe abstrata (a "mãe")
#   Guerreiro  -> filha de Personagem
#   Mago       -> filha de Personagem
#   Arqueiro   -> filha de Personagem

from abc import ABC, abstractmethod


class Personagem(ABC):
    """Classe abstrata. Não dá para criar um Personagem direto."""

    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def receber_dano(self, dano):
        self.vida = self.vida - dano

    @abstractmethod
    def atacar(self, alvo):
        pass

    def __str__(self):
        return f"{self.nome} - Vida: {self.vida}"


class Guerreiro(Personagem):
    """Personagem forte que bate de perto."""

    def __init__(self, nome, vida, ataque, forca):
        super().__init__(nome, vida, ataque)
        self.forca = forca

    def atacar(self, alvo):
        alvo.receber_dano(self.ataque + self.forca)

    def __str__(self):
        return f"Guerreiro {self.nome} - Vida: {self.vida}"


class Mago(Personagem):
    """Personagem que usa mana para atacar."""

    def __init__(self, nome, vida, ataque, mana):
        super().__init__(nome, vida, ataque)
        self.mana = mana

    def atacar(self, alvo):
        alvo.receber_dano(self.ataque * 2)
        self.mana = self.mana - 10

    def __str__(self):
        return f"Mago {self.nome} - Vida: {self.vida}"


class Arqueiro(Personagem):
    """Personagem que atira flechas."""

    def __init__(self, nome, vida, ataque, flechas):
        super().__init__(nome, vida, ataque)
        self.flechas = flechas

    def atacar(self, alvo):
        alvo.receber_dano(self.ataque)
        self.flechas = self.flechas - 1

    def __str__(self):
        return f"Arqueiro {self.nome} - Vida: {self.vida}"


class Jogador:
    """A pessoa que joga. Tem uma lista de personagens."""

    def __init__(self, nome):
        self.nome = nome
        self.personagens = []

    def adicionar_personagem(self, personagem):
        self.personagens.append(personagem)

    def __str__(self):
        return f"Jogador {self.nome} - {len(self.personagens)} personagens"


# Testando
jogador = Jogador("Ana")
jogador.adicionar_personagem(Guerreiro("Thor", 120, 10, 5))
jogador.adicionar_personagem(Mago("Merlin", 80, 8, 50))
jogador.adicionar_personagem(Arqueiro("Robin", 90, 12, 20))

print(jogador)
for personagem in jogador.personagens:
    print(personagem)

print("Guerreiro é filho de Personagem?", issubclass(Guerreiro, Personagem))
print("Mago é filho de Personagem?", issubclass(Mago, Personagem))
print("Arqueiro é filho de Personagem?", issubclass(Arqueiro, Personagem))

try:
    personagem = Personagem("Ninguém", 100, 10)
except TypeError:
    print("Erro: não dá para criar um objeto da classe abstrata Personagem")
