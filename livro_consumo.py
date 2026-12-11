#!/usr/bin/env python3
"""Livro de consumo: registro de gastos por categoria, total e maior gasto."""
import sys
from collections import defaultdict


class LivroConsumo:
    def __init__(self):
        self.registros = []  # (descricao, categoria, valor)

    def registrar(self, descricao, categoria, valor):
        if valor <= 0:
            raise ValueError("O valor precisa ser maior que zero")
        self.registros.append((descricao, categoria, float(valor)))

    def total(self):
        return sum(v for _, _, v in self.registros)

    def por_categoria(self):
        totais = defaultdict(float)
        for _, categoria, valor in self.registros:
            totais[categoria] += valor
        return dict(sorted(totais.items(), key=lambda item: -item[1]))

    def maior_gasto(self):
        return max(self.registros, key=lambda r: r[2]) if self.registros else None


def demo():
    livro = LivroConsumo()
    livro.registrar("Mercado da semana", "alimentacao", 320.50)
    livro.registrar("Conta de luz", "casa", 145.90)
    livro.registrar("Combustível", "transporte", 200.00)
    livro.registrar("Padaria", "alimentacao", 38.75)
    livro.registrar("Internet", "casa", 99.90)
    print("=== Livro de Consumo ===")
    for descricao, categoria, valor in livro.registros:
        print(f"  {descricao:<22} [{categoria}] R$ {valor:,.2f}")
    print("\nTotal por categoria:")
    for categoria, valor in livro.por_categoria().items():
        print(f"  {categoria:<14} R$ {valor:,.2f}")
    descricao, _, valor = livro.maior_gasto()
    print(f"\nTotal geral: R$ {livro.total():,.2f}")
    print(f"Maior gasto: {descricao} (R$ {valor:,.2f})")


def teste():
    livro = LivroConsumo()
    assert livro.total() == 0 and livro.maior_gasto() is None
    livro.registrar("A", "casa", 100)
    livro.registrar("B", "casa", 50)
    livro.registrar("C", "lazer", 200)
    assert livro.total() == 350
    assert livro.por_categoria() == {"lazer": 200.0, "casa": 150.0}
    assert livro.maior_gasto()[0] == "C"
    try:
        livro.registrar("D", "casa", -1); assert False
    except ValueError:
        pass
    print("OK - todos os testes passaram")


if __name__ == "__main__":
    teste() if "--teste" in sys.argv else demo()
