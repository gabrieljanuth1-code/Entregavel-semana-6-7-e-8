# 7. TESTES E DEMONSTRAÇÃO (JOGO COMPLETO)
#
# Pedido: criar pelo menos 10 objetos, mostrar o polimorfismo passando por uma
# lista com objetos de classes diferentes e usar try/except para entradas
# inválidas.
#
# Resolução: aqui juntei tudo dos itens 1 a 6 num jogo de batalha:
#   - 5 classes: Jogador, Personagem (abstrata), Guerreiro, Mago e Arqueiro
#   - __init__ e __str__ em todas, e __repr__, __eq__ e __lt__ no Personagem
#   - @property validando nome, email, nivel e vida
#   - herança com super().__init__()
#   - polimorfismo no atacar()
# No final crio 2 jogadores com 4 personagens cada (10 objetos), faço uma
# batalha entre os times e testo os erros.

from abc import ABC, abstractmethod


class Personagem(ABC):
    """Classe abstrata com o que todo personagem tem."""

    def __init__(self, nome, vida_maxima, ataque):
        self.nome = nome
        self.vida_maxima = vida_maxima
        self.vida = vida_maxima
        self.ataque = ataque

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

    def esta_vivo(self):
        return self.vida > 0

    @abstractmethod
    def atacar(self, alvo):
        pass

    def __str__(self):
        return f"{self.nome} | Vida: {self.vida}/{self.vida_maxima}"

    def __repr__(self):
        return f"Personagem('{self.nome}', {self.vida})"

    def __eq__(self, outro):
        return self.nome == outro.nome

    def __lt__(self, outro):
        return self.vida < outro.vida


class Guerreiro(Personagem):
    """Personagem forte que bate de perto."""

    def __init__(self, nome, vida_maxima, ataque, forca):
        super().__init__(nome, vida_maxima, ataque)
        self.forca = forca

    def atacar(self, alvo):
        dano = self.ataque + self.forca
        alvo.receber_dano(dano)
        print(f"  {self.nome} deu um golpe de espada em {alvo.nome}: {dano} de dano")

    def __str__(self):
        return f"Guerreiro {self.nome} | Vida: {self.vida}/{self.vida_maxima} | Força: {self.forca}"


class Mago(Personagem):
    """Personagem que usa mana. Sem mana, o ataque fica fraco."""

    def __init__(self, nome, vida_maxima, ataque, mana):
        super().__init__(nome, vida_maxima, ataque)
        self.mana = mana

    def atacar(self, alvo):
        if self.mana >= 10:
            dano = self.ataque * 2
            self.mana = self.mana - 10
            print(f"  {self.nome} jogou uma bola de fogo em {alvo.nome}: {dano} de dano")
        else:
            dano = self.ataque // 2
            print(f"  {self.nome} está sem mana e bateu com o cajado em {alvo.nome}: {dano} de dano")
        alvo.receber_dano(dano)

    def __str__(self):
        return f"Mago {self.nome} | Vida: {self.vida}/{self.vida_maxima} | Mana: {self.mana}"


class Arqueiro(Personagem):
    """Personagem que atira flechas. Sem flechas, dá um soco."""

    def __init__(self, nome, vida_maxima, ataque, flechas):
        super().__init__(nome, vida_maxima, ataque)
        self.flechas = flechas

    def atacar(self, alvo):
        if self.flechas > 0:
            dano = self.ataque
            self.flechas = self.flechas - 1
            print(f"  {self.nome} atirou uma flecha em {alvo.nome}: {dano} de dano")
        else:
            dano = 2
            print(f"  {self.nome} está sem flechas e deu um soco em {alvo.nome}: {dano} de dano")
        alvo.receber_dano(dano)

    def __str__(self):
        return f"Arqueiro {self.nome} | Vida: {self.vida}/{self.vida_maxima} | Flechas: {self.flechas}"


class Jogador:
    """A pessoa que joga. Tem um time de personagens."""

    def __init__(self, nome, email, nivel):
        self.nome = nome
        self.email = email
        self.nivel = nivel
        self.personagens = []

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

    def adicionar_personagem(self, personagem):
        if not isinstance(personagem, Personagem):
            raise ValueError("Só dá para adicionar personagens no time")
        self.personagens.append(personagem)

    def personagens_vivos(self):
        vivos = []
        for personagem in self.personagens:
            if personagem.esta_vivo():
                vivos.append(personagem)
        return vivos

    def __str__(self):
        return f"Jogador: {self.nome} | Nível: {self.nivel} | Personagens vivos: {len(self.personagens_vivos())}"


def turno(atacante, defensor):
    """Cada personagem vivo do atacante bate no primeiro vivo do defensor."""
    for personagem in atacante.personagens_vivos():
        inimigos = defensor.personagens_vivos()
        if len(inimigos) == 0:
            return
        personagem.atacar(inimigos[0])  # polimorfismo: cada um ataca do seu jeito
        if not inimigos[0].esta_vivo():
            print(f"  >>> {inimigos[0].nome} saiu da batalha!")


# ===================== DEMONSTRAÇÃO =====================

print("===== CRIANDO OS OBJETOS =====")
ana = Jogador("Ana", "ana@email.com", 15)
bruno = Jogador("Bruno", "bruno@email.com", 12)

ana.adicionar_personagem(Guerreiro("Thor", 60, 10, 5))
ana.adicionar_personagem(Mago("Merlin", 40, 9, 20))
ana.adicionar_personagem(Arqueiro("Robin", 45, 12, 5))
ana.adicionar_personagem(Guerreiro("Conan", 55, 9, 4))

bruno.adicionar_personagem(Guerreiro("Brutus", 65, 11, 3))
bruno.adicionar_personagem(Mago("Morgana", 40, 10, 30))
bruno.adicionar_personagem(Arqueiro("Legolas", 45, 13, 5))
bruno.adicionar_personagem(Mago("Gandalf", 50, 8, 60))

for jogador in [ana, bruno]:
    print(jogador)
    for personagem in jogador.personagens:
        print("  ", personagem)

print("\n===== BATALHA (POLIMORFISMO) =====")
rodada = 1
while len(ana.personagens_vivos()) > 0 and len(bruno.personagens_vivos()) > 0:
    print(f"\n--- Rodada {rodada} ---")
    print(f"Time da {ana.nome} ataca:")
    turno(ana, bruno)
    print(f"Time do {bruno.nome} ataca:")
    turno(bruno, ana)
    rodada = rodada + 1

if len(ana.personagens_vivos()) > 0:
    vencedor = ana
else:
    vencedor = bruno
print(f"\nVencedor: {vencedor.nome}!")

print("\n===== MÉTODOS ESPECIAIS =====")
time_da_ana = ana.personagens
print("repr do time da Ana:", time_da_ana)
print("Thor == Conan?", time_da_ana[0] == time_da_ana[3])
print("Personagem da Ana com mais vida:", max(time_da_ana))
print("Ranking de vida do time da Ana:")
for personagem in sorted(time_da_ana, reverse=True):
    print("  ", personagem)

print("\n===== TESTANDO ERROS =====")

try:
    Jogador("", "teste@email.com", 5)
except ValueError as erro:
    print("Erro:", erro)

try:
    Jogador("Eva", "evaemail", 5)
except ValueError as erro:
    print("Erro:", erro)

try:
    Jogador("Eva", "eva@email.com", 0)
except ValueError as erro:
    print("Erro:", erro)

try:
    ana.personagens[0].receber_dano(-10)
except ValueError as erro:
    print("Erro:", erro)

try:
    ana.personagens[0].vida = 999
except ValueError as erro:
    print("Erro:", erro)

try:
    ana.adicionar_personagem("Pikachu")
except ValueError as erro:
    print("Erro:", erro)

try:
    Personagem("Ninguém", 100, 10)
except TypeError:
    print("Erro: não dá para criar um objeto da classe abstrata Personagem")

print("\n===== COMO TERMINOU =====")
for jogador in [ana, bruno]:
    print(jogador)
    for personagem in jogador.personagens:
        print("  ", personagem)
