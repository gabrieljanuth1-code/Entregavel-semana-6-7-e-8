# Entregável Semana 6: Desafio Sprint 6

Jogo de RPG de batalha feito em Python usando Programação Orientada a Objetos.
Cada arquivo resolve um item do enunciado, na mesma ordem, e roda sozinho.

| Arquivo | Item do enunciado |
|---|---|
| `01_modelagem_de_classes.py` | Modelagem de classes (4+ classes, classe abstrata e herança) |
| `02_construtor_e_representacao.py` | `__init__` e `__str__` em todas as classes |
| `03_encapsulamento_com_property.py` | `@property` com getters e setters que validam |
| `04_heranca_e_super.py` | Herança e `super().__init__()` |
| `05_polimorfismo.py` | Método sobrescrito nas classes filhas |
| `06_metodos_especiais.py` | `__str__`, `__repr__`, `__eq__` e `__lt__` |
| `07_testes_e_demonstracao.py` | Jogo completo: 10 objetos, batalha com polimorfismo e `try/except` |
| `README.md` | Este documento |

## Como rodar

```bash
python 07_testes_e_demonstracao.py
```

## Diagrama de classes

```mermaid
classDiagram
    class Jogador {
        nome
        email
        nivel
        personagens
        adicionar_personagem(personagem)
        personagens_vivos()
        __init__()
        __str__()
    }

    class Personagem {
        <<abstract>>
        nome
        vida_maxima
        vida
        ataque
        receber_dano(dano)
        esta_vivo()
        atacar(alvo)*
        __str__()
        __repr__()
        __eq__()
        __lt__()
    }

    class Guerreiro {
        forca
        atacar(alvo)
    }

    class Mago {
        mana
        atacar(alvo)
    }

    class Arqueiro {
        flechas
        atacar(alvo)
    }

    Personagem <|-- Guerreiro
    Personagem <|-- Mago
    Personagem <|-- Arqueiro
    Jogador --> Personagem : tem vários
```

## Por que herança ou composição

- **Herança:** `Guerreiro`, `Mago` e `Arqueiro` **são** personagens, então herdam de
  `Personagem`. Assim o código de vida, `receber_dano()` e `esta_vivo()` fica só na classe
  mãe, e as filhas usam `super().__init__()` para não repetir o construtor.
- **Classe abstrata:** `Personagem` é abstrata porque não existe um "personagem genérico"
  no jogo. Ela obriga as filhas a criar o método `atacar()`.
- **Composição:** o `Jogador` **tem** personagens (uma lista com o time dele). Aqui não faz
  sentido herança, porque um jogador não é um personagem.

## Polimorfismo

O método `atacar()` é chamado do mesmo jeito em todos os personagens, mas cada um faz
uma coisa:

- `Guerreiro`: golpe de espada (ataque + força)
- `Mago`: bola de fogo (ataque x 2, gasta 10 de mana). Sem mana, bate com o cajado.
- `Arqueiro`: flechada (gasta 1 flecha). Sem flechas, dá um soco.

```python
for personagem in jogador.personagens_vivos():
    personagem.atacar(inimigo)
```

## Validações com @property

| Atributo | Regra |
|---|---|
| `Jogador.nome` | não pode ser vazio |
| `Jogador.email` | precisa ter `@` e `.` |
| `Jogador.nivel` | tem que ser de 1 a 100 |
| `Personagem.vida` | nunca fica negativa (se o dano passar, a vida fica 0) e não passa da vida máxima |
| dano | não pode ser negativo |
| time do jogador | só aceita objetos que são `Personagem` |

Se algum valor estiver errado, o setter dá `ValueError` e o objeto não é criado
ou não é alterado.

## Exemplo de uso

```python
ana = Jogador("Ana", "ana@email.com", 15)
ana.adicionar_personagem(Guerreiro("Thor", 60, 10, 5))
ana.adicionar_personagem(Mago("Merlin", 40, 9, 20))

ogro = Guerreiro("Ogro", 100, 5, 5)
for personagem in ana.personagens:
    personagem.atacar(ogro)
print(ogro)

try:
    ana.nivel = 500
except ValueError as erro:
    print("Erro:", erro)
```
