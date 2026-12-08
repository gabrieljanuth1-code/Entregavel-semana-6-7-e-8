# 4. HERANÇA E super()
#
# Pedido: usar herança para reaproveitar o código da classe mãe (relação
# "é um") e chamar super().__init__(...) nas classes filhas.
#
# Resolução: a classe Personagem tem o que todo personagem tem (nome, vida,
# ataque, receber_dano e curar). Guerreiro, Mago e Arqueiro SÃO personagens,
# então herdam tudo isso e chamam super().__init__() para não repetir código.
# Cada filha só adiciona o que é dela:
#   Guerreiro -> forca
#   Mago      -> mana
#   Arqueiro  -> flechas


class Personagem:
    """Classe mãe com o que todo personagem tem."""

    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def receber_dano(self, dano):
        self.vida = self.vida - dano

    def curar(self, quantidade):
        self.vida = self.vida + quantidade

    def __str__(self):
        return f"{self.nome} | Vida: {self.vida} | Ataque: {self.ataque}"


class Guerreiro(Personagem):
    """Guerreiro é um Personagem, mas tem força."""

    def __init__(self, nome, vida, ataque, forca):
        super().__init__(nome, vida, ataque)  # usa o construtor da mãe
        self.forca = forca

    def __str__(self):
        return f"Guerreiro {self.nome} | Vida: {self.vida} | Ataque: {self.ataque} | Força: {self.forca}"


class Mago(Personagem):
    """Mago é um Personagem, mas tem mana."""

    def __init__(self, nome, vida, ataque, mana):
        super().__init__(nome, vida, ataque)  # usa o construtor da mãe
        self.mana = mana

    def __str__(self):
        return f"Mago {self.nome} | Vida: {self.vida} | Ataque: {self.ataque} | Mana: {self.mana}"


class Arqueiro(Personagem):
    """Arqueiro é um Personagem, mas tem flechas."""

    def __init__(self, nome, vida, ataque, flechas):
        super().__init__(nome, vida, ataque)  # usa o construtor da mãe
        self.flechas = flechas

    def __str__(self):
        return f"Arqueiro {self.nome} | Vida: {self.vida} | Ataque: {self.ataque} | Flechas: {self.flechas}"


# Testando
guerreiro = Guerreiro("Thor", 120, 10, 5)
mago = Mago("Merlin", 80, 8, 50)
arqueiro = Arqueiro("Robin", 90, 12, 20)

print(guerreiro)
print(mago)
print(arqueiro)

print("\nGuerreiro é um Personagem?", isinstance(guerreiro, Personagem))
print("Mago é um Personagem?", isinstance(mago, Personagem))
print("Arqueiro é um Personagem?", isinstance(arqueiro, Personagem))

# receber_dano() e curar() não foram escritos nas filhas, vieram da mãe
guerreiro.receber_dano(30)
mago.receber_dano(20)
mago.curar(10)
print("\nDepois de usar os métodos herdados da mãe:")
print(guerreiro)
print(mago)
