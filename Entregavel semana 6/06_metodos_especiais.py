# 6. MÉTODOS ESPECIAIS (DUNDER)
#
# Pedido: implementar métodos como __str__, __repr__ e, se fizer sentido,
# __eq__ e __lt__.
#
# Resolução: na classe Personagem eu fiz:
#   __str__  -> texto para o usuário (usado no print)
#   __repr__ -> texto para o programador (aparece quando imprime uma lista)
#   __eq__   -> dois personagens são iguais se tiverem o mesmo nome
#   __lt__   -> um personagem é "menor" que outro se tiver menos vida
#               (isso faz o sorted() e o max() funcionarem)


class Personagem:
    """Personagem com métodos especiais."""

    def __init__(self, nome, classe, vida):
        self.nome = nome
        self.classe = classe
        self.vida = vida

    def __str__(self):
        return f"{self.classe} {self.nome} - Vida: {self.vida}"

    def __repr__(self):
        return f"Personagem('{self.nome}', '{self.classe}', {self.vida})"

    def __eq__(self, outro):
        return self.nome == outro.nome

    def __lt__(self, outro):
        return self.vida < outro.vida


# Testando
thor = Personagem("Thor", "Guerreiro", 120)
merlin = Personagem("Merlin", "Mago", 80)
robin = Personagem("Robin", "Arqueiro", 95)
outro_thor = Personagem("Thor", "Guerreiro", 120)

print("__str__:", thor)
print("__repr__:", repr(thor))
print("Lista (usa o __repr__):", [thor, merlin, robin])

print("\n__eq__:")
print("thor == outro_thor?", thor == outro_thor)
print("thor == merlin?", thor == merlin)

print("\n__lt__:")
print("merlin < thor?", merlin < thor)
print("Quem tem mais vida (max usa o __lt__):", max([thor, merlin, robin]))

print("\nRanking de vida (sorted usa o __lt__):")
for personagem in sorted([thor, merlin, robin]):
    print(personagem)
