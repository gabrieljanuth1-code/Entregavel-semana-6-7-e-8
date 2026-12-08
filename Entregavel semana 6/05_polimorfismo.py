# 5. POLIMORFISMO
#
# Pedido: ter pelo menos um método sobrescrito nas classes filhas, mostrando
# que objetos diferentes respondem à mesma chamada de jeitos diferentes.
#
# Resolução: as três filhas sobrescrevem o método atacar():
#   Guerreiro -> golpe de espada (ataque + força)
#   Mago      -> bola de fogo (ataque x 2, gasta mana)
#   Arqueiro  -> flechada (gasta uma flecha)
# No final eu passo por uma lista com os três e chamo o mesmo método.

from abc import ABC, abstractmethod


class Personagem(ABC):
    """Classe abstrata dos personagens."""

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
        return f"{self.nome} | Vida: {self.vida}"


class Guerreiro(Personagem):
    """Personagem forte que bate de perto."""

    def __init__(self, nome, vida, ataque, forca):
        super().__init__(nome, vida, ataque)
        self.forca = forca

    def atacar(self, alvo):
        dano = self.ataque + self.forca
        alvo.receber_dano(dano)
        print(f"{self.nome} deu um golpe de espada em {alvo.nome}: {dano} de dano")


class Mago(Personagem):
    """Personagem que usa mana para atacar."""

    def __init__(self, nome, vida, ataque, mana):
        super().__init__(nome, vida, ataque)
        self.mana = mana

    def atacar(self, alvo):
        dano = self.ataque * 2
        alvo.receber_dano(dano)
        self.mana = self.mana - 10
        print(f"{self.nome} jogou uma bola de fogo em {alvo.nome}: {dano} de dano (mana: {self.mana})")


class Arqueiro(Personagem):
    """Personagem que atira flechas."""

    def __init__(self, nome, vida, ataque, flechas):
        super().__init__(nome, vida, ataque)
        self.flechas = flechas

    def atacar(self, alvo):
        dano = self.ataque
        alvo.receber_dano(dano)
        self.flechas = self.flechas - 1
        print(f"{self.nome} atirou uma flecha em {alvo.nome}: {dano} de dano (flechas: {self.flechas})")


# Testando: uma lista com personagens de tipos diferentes
herois = [
    Guerreiro("Thor", 120, 10, 5),
    Mago("Merlin", 80, 8, 50),
    Arqueiro("Robin", 90, 12, 20),
]
monstro = Guerreiro("Ogro", 200, 5, 5)

print("Todos os heróis atacam o ogro com o mesmo método atacar():\n")
for heroi in herois:
    heroi.atacar(monstro)  # mesma chamada, cada um faz uma coisa

print("\nComo o ogro ficou:")
print(monstro)
